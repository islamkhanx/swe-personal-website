"""The question version and answer-linked coaching used in a short practice session."""
import json
import re
from pathlib import Path

QUESTIONS = json.loads(Path(__file__).with_name("questions.json").read_text())
COPY = {
    "en": {
        "action": "You named an action you took. Explain why you chose it and which part you owned.",
        "context": "Use this part of your answer to name one action you personally took.",
        "measure": "You gave a measurement. Add the baseline and how you measured the change.",
        "check": "You described a way to check the result. Add what you observed before and after.",
        "outcome": "Make the result easier to follow by giving one observation from before and after the change.",
    },
    "ru": {
        "action": "Вы назвали конкретное действие. Объясните, почему выбрали его и за какую часть отвечали лично.",
        "context": "Развейте эту мысль и назовите одно действие, которое вы выполнили лично.",
        "measure": "Вы привели измерение. Добавьте исходное значение и поясните, как измеряли изменение.",
        "check": "Вы описали способ проверки. Уточните, что вы наблюдали до и после изменения.",
        "outcome": "Чтобы пояснить результат, приведите по одному наблюдению до и после изменения.",
    },
    "kk": {
        "action": "Нақты әрекетіңізді атадыңыз. Неліктен оны таңдағаныңызды және қай бөлігіне өзіңіз жауапты болғаныңызды түсіндіріңіз.",
        "context": "Осы ойды дамытып, өзіңіз жасаған бір нақты әрекетті атаңыз.",
        "measure": "Өлшем келтірдіңіз. Бастапқы мәнді қосып, өзгерісті қалай өлшегеніңізді түсіндіріңіз.",
        "check": "Нәтижені қалай тексергеніңізді айттыңыз. Өзгеріске дейін және кейін не байқағаныңызды нақтылаңыз.",
        "outcome": "Нәтижені түсіндіру үшін өзгеріске дейінгі және кейінгі бір-бір бақылауды келтіріңіз.",
    },
}
ACTION = {
    "en": r"\b(?:built|added|changed|tested|fixed|removed|created|compared|replaced|implemented)\b",
    "ru": r"(?:добавил|проверил|исправил|заменил|сделал|создал|изменил|сравнил)",
    "kk": r"(?:жасадым|тексердім|қостым|өзгерттім|салыстырдым|ауыстырдым|түзеттім)",
}
CHECK = {"en": r"compar|measur|test|observ|before|after", "ru": r"сравн|измер|провер|до измен|после", "kk": r"салыстыр|өлше|тексер|дейін|кейін"}
MEASURE = {
    "en": r"\d|percent|seconds?|minutes?|twice|half",
    "ru": r"\d|процент|секунд|минут|вдвое",
    "kk": r"\d|пайыз|секунд|минут|екі есе",
}


def questions(language):
    return [{"number": i, "text": text, "audio": f"/voice-assets/q1-{language}-{i}.mp3"}
            for i, text in enumerate(QUESTIONS[language], start=1)]


def assess(language, answers):
    """Select an actual passage and a coaching prompt for each committed answer."""
    result = []
    for index, answer in enumerate(answers):
        checks = [(ACTION[language], "action")] if index == 0 else [
            (MEASURE[language], "measure"), (CHECK[language], "check")]
        sentences = re.split(r"(?<=[.!?…])\s+", answer.strip())
        excerpt, key = sentences[0], "context" if index == 0 else "outcome"
        for pattern, category in checks:
            match = next((s for s in sentences if re.search(pattern, s, re.I)), None)
            if match:
                excerpt, key = match, category
                break
        result.append({"turn": index + 1, "excerpt": excerpt[:320], "advice": COPY[language][key]})
    return result
