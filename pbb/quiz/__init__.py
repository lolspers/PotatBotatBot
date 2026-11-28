import re
from collections.abc import Callable

from .quizes import quiz_lambdas

WRITTEN_NUMBERS: dict[str, float] = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10,
    "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6,
    "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10,
    "once": 1, "twice": 2, "thrice": 3,
}

numPattern = re.compile(r"\d+(?:(?:\.|,)\d+)?")
writtenNumPattern = re.compile("|".join(WRITTEN_NUMBERS), flags=re.IGNORECASE)


def quizAnswer(quiz: str) -> float | None:
    quiz = quiz.removesuffix("(You have five minutes to answer correctly, time starts now!)")
    quiz = quiz.strip()

    numbers = numPattern.findall(quiz)
    for number in numbers:
        quiz = quiz.replace(number, "{n}", 1)

    numbers = [float(number.replace(",", ".")) for number in numbers]

    answer_lambda = quiz_lambdas.get(quiz)

    if not answer_lambda:
        writtenNumbers = writtenNumPattern.findall(quiz)
        for number in writtenNumbers:
            quiz = quiz.replace(number, "{w}", 1)
        numbers += [WRITTEN_NUMBERS[number.lower()] for number in writtenNumbers]
        answer_lambda = quiz_lambdas.get(quiz)

    if not isinstance(answer_lambda, Callable):
        return None

    return round(answer_lambda(numbers), 3)

