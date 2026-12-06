import pytest

from backend.voice_interview.role_practice import grade, is_correct, role_questions


@pytest.mark.parametrize(("role", "language", "spoken"), [
    ("java", "en", ["One element.", "The set contains two elements."]),
    ("java", "ru", ["Один элемент.", "В множестве два элемента."]),
    ("java", "kk", ["Жиында бір элемент бар.", "Екі элемент."]),
    ("data", "en", ["Two rows.", "Three."]),
    ("data", "ru", ["Две строки.", "Три записи."]),
    ("data", "kk", ["Екі жол.", "Үш."]),
    ("ml", "en", ["Seventy-five percent.", "Sixty percent."]),
    ("ml", "ru", ["Семьдесят пять процентов.", "60%."]),
    ("ml", "kk", ["Жетпіс бес пайыз.", "Алпыс пайыз."]),
])
def test_spoken_numbers_and_localized_feedback(role, language, spoken):
    prompts = role_questions(role, language)
    scored = grade(language, prompts, spoken)
    assert scored["result"] == {"score": 2, "max_score": 2, "pass_score": 1, "passed": True}
    for i, item in enumerate(scored["items"]):
        assert item["turn"] == i + 1 and item["score"] == item["max_score"] == 1
        assert item["excerpt"] == spoken[i] and str(item["expected"]) in item["advice"]
        assert prompts[i]["audio"] == f"/voice-assets/v2-{role}-{language}-{i+1}.mp3"


@pytest.mark.parametrize(("answer", "language"), [
    ("twenty-one", "en"), ("one hundred", "en"), ("one or two", "en"), ("not one", "en"),
    ("0.1", "en"), ("-1", "en"), ("1.25", "en"), ("I changed one thing", "en"),
    ("один или два", "ru"), ("не один", "ru"), ("1,5", "ru"),
    ("бір емес", "kk"), ("бір не екі", "kk"),
])
def test_rejects_negated_ambiguous_and_wrong_values(answer, language):
    assert not is_correct(answer, 1, "java", language)


@pytest.mark.parametrize(("answers", "score", "passed"), [
    (["4", "5"], 0, False),
    (["2", "5"], 1, True),
    (["2", "3"], 2, True),
])
def test_pass_cutoff(answers, score, passed):
    scored = grade("en", role_questions("data", "en"), answers)
    assert scored["result"] == {"score": score, "max_score": 2, "pass_score": 1, "passed": passed}
    assert sum(item["score"] for item in scored["items"]) == score
