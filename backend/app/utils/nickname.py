import random

PREFIXES = ["shadow", "ghost", "void", "mist", "echo"]


def generate_nickname() -> str:
    return f"{random.choice(PREFIXES)}_{random.randint(1000, 9999)}"
