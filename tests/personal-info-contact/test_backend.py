"""Exercise the real HTTP reader with disposable signed session tokens and authored fixtures."""
from html.parser import HTMLParser
import json
import os
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient

from backend.personal_info_contact.app import create_app

ORIGIN = "https://portfolio.example"
ISSUER = "https://pws-fixture.clerk.accounts.dev"
LOCALES = ("en", "ru", "kk")
READER_CONTENT = {
    "goals": [{"text": {locale: f"PRIVATE_GOAL_{locale}" for locale in LOCALES}}],
    "work": [{"id": "fixture-role", "title": "Fixture role", "highlights": [
        {"text": {locale: f"PRIVATE_WORK_{locale}" for locale in LOCALES}}
    ]}],
}


def expected_reader(locale):
    return {
        "goals": [goal["text"][locale] for goal in READER_CONTENT["goals"]],
        "work": [
            {"id": role["id"], "title": role["title"],
             "highlights": [item["text"][locale] for item in role["highlights"]]}
            for role in READER_CONTENT["work"]
        ],
    }


class ProfileAccessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        cls.public_key = cls.key.public_key().public_bytes(
            serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        path = Path(self.temp.name)
        self.private = path / "reader.json"
        self.payload = {
            lang: {"background": f"PRIVATE_FIXTURE_{lang}", "futurePlans": f"PRIVATE_PLANS_{lang}"}
            for lang in LOCALES
        }
        self.private.write_text(json.dumps(self.payload), encoding="utf-8")
        env = patch.dict(os.environ, {
            "PROFILE_DETAILS_FILE": str(self.private),
            "PROFILE_READER_CONTENT_JSON": json.dumps(READER_CONTENT),
            "CLERK_JWT_KEY": self.public_key,
            "PROFILE_CLERK_ISSUER": ISSUER,
            "PROFILE_AUTHORIZED_PARTIES": ORIGIN
        })
        env.start()
        self.addCleanup(env.stop)
        self.client = TestClient(create_app())
        self.addCleanup(self.client.close)

    def token(self, subject="user_fixture_A", **overrides):
        now = int(time.time())
        claims = {
            "sub": subject, "sid": "sess_" + subject, "iss": ISSUER,
            "azp": ORIGIN, "iat": now, "nbf": now - 1, "exp": now + 120,
            "v": 2
        }
        return jwt.encode(claims | overrides, self.key, algorithm="RS256")

    def read(self, locale="en", token=None):
        headers = {"Authorization": "Bearer " + token} if token else {}
        return self.client.get(f"/api/profile/{locale}/details", headers=headers)

    def test_pc13_guest_and_fresh_signed_out_requests_are_denied(self):
        self.assertEqual(self.read().status_code, 401)
        self.assertEqual(self.read(token=self.token()).status_code, 200)
        response = self.read()
        self.assertEqual(response.status_code, 401)
        self.assertIn("no-store", response.headers["cache-control"])
        self.assertNotIn("PRIVATE_", response.text)

    def test_pc14_two_verified_readers_receive_same_localized_fixed_sections(self):
        for locale in LOCALES:
            for subject in ("user_fixture_A", "user_fixture_B"):
                with self.subTest(locale=locale, subject=subject):
                    response = self.read(locale, self.token(subject))
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response.json(), self.payload[locale] | expected_reader(locale))
                    self.assertEqual(response.headers["content-language"], locale)
                    self.assertIn("no-store", response.headers["cache-control"])

    def test_pc15_invalid_expired_and_unrelated_sessions_are_denied(self):
        tokens = [
            "invalid", self.token(exp=int(time.time()) - 180),
            self.token(iss="https://other.example"), self.token(azp="https://other.example"),
            self.token(sid=""), self.token(sts="pending")
        ]
        for token in tokens:
            with self.subTest():
                self.assertEqual(self.read(token=token).status_code, 401)

    def test_pc16_unsupported_locale_and_write_methods_are_rejected(self):
        self.assertEqual(self.read("de", self.token()).status_code, 404)
        response = self.client.post("/api/profile/en/details", json={"futurePlans": "change"})
        self.assertEqual(response.status_code, 405)
        self.assertEqual(self.read(token=self.token()).json(), self.payload["en"] | expected_reader("en"))

    def test_pc17_reviewed_default_and_broken_server_content_have_safe_responses(self):
        with patch.dict(os.environ, {"PROFILE_DETAILS_FILE": ""}):
            for locale in LOCALES:
                details = self.read(locale, self.token()).json()
                self.assertEqual(details, {"background": None, "futurePlans": None} | expected_reader(locale))

        self.private.write_text('{"en":', encoding="utf-8")
        response = self.read(token=self.token())
        self.assertEqual(response.status_code, 503)
        self.assertIn("no-store", response.headers["cache-control"])
        self.assertNotIn(str(self.private), response.text)

    def test_legacy_optional_file_without_new_configuration(self):
        del os.environ["PROFILE_READER_CONTENT_JSON"]
        self.assertEqual(self.read("kk", self.token()).json(), self.payload["kk"] | {"goals": [], "work": []})

    def test_invalid_reader_configuration_is_private_and_fails_closed(self):
        for invalid in ("", "{", '{"goals":[]}', json.dumps({
            "goals": [{"text": {"en": "PRIVATE_PARTIAL"}}], "work": []
        })):
            with self.subTest(config=invalid), patch.dict(os.environ, {"PROFILE_READER_CONTENT_JSON": invalid}):
                response = self.read("en", self.token())
                self.assertEqual(response.status_code, 503)
                self.assertIn("no-store", response.headers["cache-control"])
                self.assertNotIn("PRIVATE_", response.text)
                self.assertEqual(self.read("en").status_code, 401)

    def test_pc18_missing_auth_configuration_denies_bearer_request(self):
        with patch.dict(os.environ, {"CLERK_JWT_KEY": "", "PROFILE_CLERK_ISSUER": "", "PROFILE_AUTHORIZED_PARTIES": ""}):
            response = self.read(token=self.token())
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("PRIVATE_", response.text)
        self.assertIn("no-store", response.headers["cache-control"])

    def test_pc19_private_file_and_editorial_sources_are_not_served(self):
        for path in ("/reader.json", "/en/reader.json", "/content/profile/overview.json",
                     "/backend/personal_info_contact/reader_content.json", "/docs/content/education.md"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 404)
        dist = Path(__file__).resolve().parents[2] / "frontend/personal-info-contact/dist"
        files = [f for f in dist.rglob('*') if f.suffix in {'.html', '.js', '.json', '.css'}]
        self.assertTrue(files, 'build the production website before the asset audit')
        protected = [item["text"][lang] for item in READER_CONTENT["goals"] for lang in LOCALES]
        protected.extend(fact["text"][lang] for role in READER_CONTENT["work"]
                         for fact in role["highlights"] for lang in LOCALES)
        for f in files:
            contents = f.read_text(encoding="utf-8")
            for marker in ["PRIVATE_FIXTURE_", "PRIVATE_PLANS_", "SRC-EDU-01", "classification", "evidenceNote", *protected]:
                self.assertNotIn(marker, contents, str(f))


class ExtractText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pieces = []

    def handle_data(self, data):
        self.pieces.append(data)


class PublicProfileTests(unittest.TestCase):
    def test_pc25_public_html_preserves_all_localized_approved_facts(self):
        root = Path(__file__).resolve().parents[2] / "content"
        overview = json.loads((root / "profile/overview.json").read_text())
        education = json.loads((root / "profile/education.json").read_text())
        work = json.loads((root / "profile/work.json").read_text())
        privacy = json.loads((root / "site/privacy.json").read_text())
        with TestClient(create_app()) as client:
            for lang in LOCALES:
                with self.subTest(lang=lang):
                    document = ExtractText()
                    document.feed(client.get(f"/{lang}/").text)
                    content = " ".join(document.pieces)
                    for item in overview["items"]:
                        if item["kind"] in ("introduction", "school_background", "extracurricular_activities"):
                            self.assertIn(item["text"][lang], content)
                        elif item["kind"] == "interests":
                            for sport in item["sports"]:
                                self.assertIn(sport["label"][lang], content)
                    for role in work["employment"][0]["roles"]:
                        self.assertIn(role["officialTitle"], content)
                        self.assertIn(role["publicSummary"][lang], content)
                    for subject in education["selectedCompletedSubjects"]:
                        self.assertIn(subject["name"][lang], content)
                    self.assertIn(education["broaderCoursework"]["text"][lang], content)
                    self.assertIn("PP2", content)
                    self.assertIn(work["training"][0]["evaluationNote"]["text"][lang], content)
                    notice = ExtractText()
                    notice.feed(client.get(f"/{lang}/privacy").text)
                    for section in privacy["sections"]:
                        self.assertIn(section["text"][lang], " ".join(notice.pieces))

    def test_pc26_service_handoff_serves_only_its_configured_origin(self):
        for peer, demo, app_route in (("INTERVIEW", "interview", "interviews"), ("STORYBOARD", "storyboard", "storyboards")):
            name = f"PROFILE_{peer}_ORIGIN"
            with patch.dict(os.environ, {name: "https://peer.example"}), TestClient(create_app()) as client:
                for lang in LOCALES:
                    for route in (f"/{lang}/projects/{demo}", f"/{lang}/app/{app_route}"):
                        response = client.get(route, follow_redirects=False)
                        self.assertEqual(response.status_code, 307)
                        self.assertEqual(response.headers["location"], "https://peer.example" + route)
            with patch.dict(os.environ, {name: ""}), TestClient(create_app()) as client:
                response = client.get(f"/ru/projects/{demo}")
                self.assertEqual(response.status_code, 503)
                self.assertIn("Предпросмотр проекта недоступен", response.text)
            with patch.dict(os.environ, {name: "http://invalid.example"}), self.assertRaises(ValueError):
                create_app()

    def test_pc27_public_directory_rejected_for_private_reader_file(self):
        path = Path(__file__).resolve().parents[2] / "frontend/personal-info-contact/dist/_profile/reader.json"
        with patch.dict(os.environ, {"PROFILE_DETAILS_FILE": str(path)}), self.assertRaises(ValueError):
            create_app()


if __name__ == "__main__":
    unittest.main()
