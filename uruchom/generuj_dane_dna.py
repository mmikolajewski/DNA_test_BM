import os
import random


DNA = "ACGT"
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "dane")


CONFIG = {
    "male": {
        "count": 6,
        "ancestor_length": 40,
        "min_length": 34,
        "max_length": 40,
    },
    "srednie": {
        "count": 8,
        "ancestor_length": 80,
        "min_length": 68,
        "max_length": 80,
    },
    "wieksze": {
        "count": 10,
        "ancestor_length": 145,
        "min_length": 120,
        "max_length": 150,
    },
}


DIFFICULTY = {
    "latwe": {
        "mutation": 0.04,
        "delete": 0.015,
        "insert": 0.015,
        "max_insert": 1,
    },
    "srednie": {
        "mutation": 0.12,
        "delete": 0.04,
        "insert": 0.04,
        "max_insert": 2,
    },
    "trudne": {
        "mutation": 0.22,
        "delete": 0.08,
        "insert": 0.07,
        "max_insert": 3,
    },
}


FILES = [
    ("male", "latwe", 1),
    ("male", "latwe", 2),
    ("male", "latwe", 3),
    ("male", "srednie", 1),
    ("male", "srednie", 2),
    ("male", "trudne", 1),
    ("male", "trudne", 2),
    ("srednie", "latwe", 1),
    ("srednie", "latwe", 2),
    ("srednie", "srednie", 1),
    ("srednie", "srednie", 2),
    ("srednie", "trudne", 1),
    ("srednie", "trudne", 2),
    ("wieksze", "srednie", 1),
    ("wieksze", "srednie", 2),
    ("wieksze", "srednie", 3),
    ("wieksze", "trudne", 1),
    ("wieksze", "trudne", 2),
]


def random_dna(rng, length):
    return "".join(rng.choice(DNA) for _ in range(length))


def different_base(rng, base):
    choices = [letter for letter in DNA if letter != base]
    return rng.choice(choices)


def adjust_length(rng, sequence, min_length, max_length):
    sequence = list(sequence)

    while len(sequence) > max_length:
        del sequence[rng.randrange(len(sequence))]

    while len(sequence) < min_length:
        position = rng.randrange(len(sequence) + 1)
        sequence.insert(position, rng.choice(DNA))

    return "".join(sequence)


def mutate_sequence(rng, ancestor, size_class, difficulty):
    size = CONFIG[size_class]
    diff = DIFFICULTY[difficulty]
    sequence = []

    for base in ancestor:
        if rng.random() >= diff["delete"]:
            if rng.random() < diff["mutation"]:
                sequence.append(different_base(rng, base))
            else:
                sequence.append(base)

        if rng.random() < diff["insert"]:
            for _ in range(rng.randint(1, diff["max_insert"])):
                sequence.append(rng.choice(DNA))

    return adjust_length(rng, "".join(sequence), size["min_length"], size["max_length"])


def write_instance(size_class, difficulty, number):
    seed = 1000 + number + len(size_class) * 100 + len(difficulty) * 10
    rng = random.Random(seed)
    size = CONFIG[size_class]
    ancestor = random_dna(rng, size["ancestor_length"])
    sequences = [
        mutate_sequence(rng, ancestor, size_class, difficulty)
        for _ in range(size["count"])
    ]

    filename = f"dna_{size_class}_{difficulty}_{number:02d}.txt"
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as file:
        file.write("\n".join(sequences))
        file.write("\n")

    lengths = ", ".join(str(len(seq)) for seq in sequences)
    print(f"{filename}: {len(sequences)} sekwencji, dlugosci {lengths}")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for size_class, difficulty, number in FILES:
        write_instance(size_class, difficulty, number)


if __name__ == "__main__":
    main()
