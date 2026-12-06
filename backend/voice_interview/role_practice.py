"""Versioned two-question practice tracks. Scoring accepts a single whole-number response."""
import json
import re
import unicodedata
from pathlib import Path
from typing import Literal

Role = Literal["java", "data", "ml"]
PROMPTS = json.loads(Path(__file__).with_name("role_questions.json").read_text(encoding="utf-8"))
PASS_SCORE = 1

# Each explanation is saved with the original question for sessions resumed after a release.
KEYS = {
    "java": {
        "expected": [1, 2],
        "en": ["1. Inserting red twice leaves one distinct string in a HashSet.",
               "2. Red and blue are distinct strings. Inserting blue again adds no element."],
        "ru": ["1. После двух добавлений строки red в HashSet остаётся одно уникальное значение.",
               "2. В множестве две разные строки, red и blue. Повторное добавление blue не меняет размер."],
        "kk": ["1. Red жолын екі рет қосқанда, HashSet жиынында бір ғана бірегей мән қалады.",
               "2. Жиында екі түрлі жол бар: red және blue. Blue жолын қайта қосқанда, жиынның өлшемі өзгермейді."],
    },
    "data": {
        "expected": [2, 3],
        "en": ["2. COUNT(price) counts ten and twenty and skips NULL.",
               "3. COUNT(*) counts every row, including the row with a NULL price."],
        "ru": ["2. COUNT(price) учитывает десять и двадцать и пропускает NULL.",
               "3. COUNT(*) учитывает все строки, в том числе строку с NULL в столбце price."],
        "kk": ["2. COUNT(price) он мен жиырманы санайды, ал NULL мәнін өткізіп жібереді.",
               "3. COUNT(*) барлық жолды, соның ішінде price мәні NULL болатын жолды да санайды."],
    },
    "ml": {
        "expected": [75, 60],
        "en": ["75%. Three of the four positive predictions are correct (3 / 4).",
               "60%. There are now five positive predictions. Three are correct (3 / 5)."],
        "ru": ["75%. Из четырёх положительных прогнозов три верные (3 / 4).",
               "60%. Теперь положительных прогнозов пять. Из них три верные (3 / 5)."],
        "kk": ["75%. Төрт оң болжамның үшеуі дұрыс (3 / 4).",
               "60%. Енді бес оң болжам бар. Оның үшеуі дұрыс (3 / 5)."],
    },
}

WORDS = {
    "en": {1: "one", 2: "two", 3: "three", 60: "sixty", 75: r"seventy[ -]five"},
    "ru": {1: "один|одна|одно", 2: "два|две", 3: "три", 60: "шестьдесят", 75: "семьдесят пять"},
    "kk": {1: "бір|біреу", 2: "екі|екеу", 3: "үш|үшеу", 60: "алпыс", 75: "жетпіс бес"},
}
INTRO = {
    "en": r"(?:my |the )?answer(?: is)?|it(?: is|'s)|there (?:is|are)|(?:the )?set (?:contains|has)|(?:the )?(?:precision|result|count|size) is|(?:it|the query) returns",
    "ru": r"(?:мой )?ответ|(?:результат|точность|ответ) (?:равен|равна)|(?:всего|получится|получаем|это)|в множестве|запрос верн[её]т",
    "kk": r"(?:менің )?жауабым|жауап|нәтижесі|нәтиже|жиында|барлығы|дәлдігі",
}
UNITS = {
    "java": {"en": r"(?:distinct )?(?:elements?|items?|strings?|values?)", "ru": r"элемент(?:а|ов)?|строк(?:а|и)?|значени(?:е|я|й)", "kk": r"элемент|жол|мән"},
    "data": {"en": r"(?:non[- ]null )?(?:rows?|values?|records?)", "ru": r"строк(?:а|и)?|запис(?:ь|и|ей)|значени(?:е|я|й)", "kk": r"жол|мән|жазба"},
    "ml": {"en": r"percent|per cent|%", "ru": r"процент(?:а|ов)?|%", "kk": r"пайыз|процент|%"},
}


def role_questions(role: Role, language: str):
    key = KEYS[role]
    return [
        {"number": n, "text": prompt, "audio": f"/voice-assets/v2-{role}-{language}-{n}.mp3",
         "role": role, "grading": {"expected": key["expected"][n-1], "explanation": key[language][n-1],
                                   "pass_score": PASS_SCORE}}
        for n, prompt in enumerate(PROMPTS[role][language], 1)
    ]


def is_correct(answer, expected, role, language):
    # Match the whole utterance. For example, "not two", "two or three" and "two hundred"
    # must never earn the mark for two. Technical questions explicitly request one number.
    text = unicodedata.normalize("NFKC", answer).casefold()
    text = text.replace("’", "'").replace("‑", "-").replace("‐", "-")
    text = " ".join(text.strip().rstrip(".!?,…").split())
    intro = rf"(?:(?:{INTRO[language]})\s*[:,—]?\s+)?"
    number = rf"(?:{expected}(?:[.,]0+)?|{WORDS[language][expected]})"
    # The percent sign may be directly attached. All word units require a word break.
    unit = rf"(?:\s+(?:{UNITS[role][language]})" + (r"|%" if role == "ml" else "") + r")?"
    ending = r"(?:\s+(?:бар|болады|шығады))?" if language == "kk" else ""
    return re.fullmatch(intro + number + unit + ending, text) is not None


def grade(language, prompts, answers):
    items = []
    for prompt, answer in zip(prompts, answers, strict=True):
        rubric = prompt["grading"]
        score = int(is_correct(answer, rubric["expected"], prompt["role"], language))
        items.append({"turn": prompt["number"], "score": score, "max_score": 1,
                      "expected": rubric["expected"], "excerpt": answer[:320], "advice": rubric["explanation"]})
    score = sum(item["score"] for item in items)
    pass_score = prompts[0]["grading"]["pass_score"]
    return {"items": items, "result": {"score": score, "max_score": len(items),
                                        "pass_score": pass_score, "passed": score >= pass_score}}
