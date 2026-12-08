import math
import random

DESCRIPTION = (
    'Answer "yes" if given number is prime. Otherwise answer "no".'
)
MIN_NUMBER = 1
MAX_NUMBER = 100
MIN_PRIME = 2


def generate_round():
    number = random.randint(MIN_NUMBER, MAX_NUMBER)  # ruff: ignore[suspicious-non-cryptographic-random-usage]

    if number < MIN_PRIME:
        correct_answer = "no"
    else:
        correct_answer = "yes"
        for i in range(MIN_PRIME, math.isqrt(number) + 1):
            if number % i == 0:
                correct_answer = "no"
                break

    return number, correct_answer
