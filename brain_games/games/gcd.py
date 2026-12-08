import math
import random

DESCRIPTION = "Find the greatest common divisor of given numbers."
MIN_NUMBER = 1
MAX_NUMBER = 100


def generate_round():
    number_1 = random.randint(MIN_NUMBER, MAX_NUMBER)  # ruff: ignore[suspicious-non-cryptographic-random-usage]
    number_2 = random.randint(MIN_NUMBER, MAX_NUMBER)  # ruff: ignore[suspicious-non-cryptographic-random-usage]

    maximo_comun_divisor = math.gcd(number_1, number_2)
    question = f"{number_1} {number_2}"

    return question, str(maximo_comun_divisor)
