import random

DESCRIPTION = "What is the result of the expression?"
MIN_NUMBER = 1
MAX_NUMBER = 100
OPERATIONS = ("suma", "resta", "multiplicación")


def generate_round():
    operacion_elegida = random.choice(OPERATIONS)  # ruff: ignore[suspicious-non-cryptographic-random-usage]
    number_1 = random.randint(MIN_NUMBER, MAX_NUMBER)  # ruff: ignore[suspicious-non-cryptographic-random-usage]
    number_2 = random.randint(MIN_NUMBER, MAX_NUMBER)  # ruff: ignore[suspicious-non-cryptographic-random-usage]

    if operacion_elegida == "suma":
        question = f"{number_1} + {number_2}"
        correct_answer = str(number_1 + number_2)

    if operacion_elegida == "resta":
        question = f"{number_1} - {number_2}"
        correct_answer = str(number_1 - number_2)

    if operacion_elegida == "multiplicación":
        question = f"{number_1} * {number_2}"
        correct_answer = str(number_1 * number_2)

    return question, correct_answer
