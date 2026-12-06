"""Exercise the real HTTP reader with disposable signed session tokens and authored fixtures."""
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
                    self.assertEqual(response.json(), self.payload[locale])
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
        self.assertEqual(self.read(token=self.token()).json(), self.payload["en"])

    def test_pc17_unpublished_and_broken_server_content_have_safe_responses(self):
        with patch.dict(os.environ, {"PROFILE_DETAILS_FILE": ""}):
            self.assertEqual(self.read(token=self.token()).json(), {"background": None, "futurePlans": None})
        self.private.write_text('{"en":', encoding="utf-8")
        response = self.read(token=self.token())
        self.assertEqual(response.status_code, 503)
        self.assertIn("no-store", response.headers["cache-control"])
        self.assertNotIn(str(self.private), response.text)

    def test_pc18_missing_auth_configuration_denies_bearer_request(self):
        with patch.dict(os.environ, {"CLERK_JWT_KEY": "", "PROFILE_CLERK_ISSUER": "", "PROFILE_AUTHORIZED_PARTIES": ""}):
            response = self.read(token=self.token())
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("PRIVATE_", response.text)
        self.assertIn("no-store", response.headers["cache-control"])

    def test_pc19_private_file_and_editorial_sources_are_not_served(self):
        for path in ("/reader.json", "/en/reader.json", "/content/profile/overview.json", "/docs/content/education.md"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 404)
        dist = Path(__file__).resolve().parents[2] / "frontend/personal-info-contact/dist"
        files = [f for f in dist.rglob('*') if f.suffix in {'.html', '.js', '.json', '.css'}]
        self.assertTrue(files, 'build the production website before the asset audit')
        for f in files:
            contents = f.read_text(encoding="utf-8")
            for marker in ("PRIVATE_FIXTURE_", "PRIVATE_PLANS_", "SRC-EDU-01", "classification", "evidenceNote"):
                self.assertNotIn(marker, contents, str(f))


if __name__ == "__main__":
    unittest.main()
