import random

DESCRIPTION = "What number is missing in the progression?"
MIN_START = 1
MAX_START = 50
MIN_STEP = 1
MAX_STEP = 50
PROGRESSION_LENGTH = 10
MIN_INDEX = 0
HIDDEN_SYMBOL = ".."


def generate_round():
    start = random.randint(MIN_START, MAX_START)  # ruff: ignore[suspicious-non-cryptographic-random-usage]
    step = random.randint(MIN_STEP, MAX_STEP)  # ruff: ignore[suspicious-non-cryptographic-random-usage]
    hidden_index = random.randint(  # ruff: ignore[suspicious-non-cryptographic-random-usage]
        MIN_INDEX, PROGRESSION_LENGTH - 1
    )

    progression = [start + i * step for i in range(PROGRESSION_LENGTH)]
    correct_answer = progression[hidden_index]
    progression[hidden_index] = HIDDEN_SYMBOL
    question = " ".join(str(x) for x in progression)

    return question, str(correct_answer)
