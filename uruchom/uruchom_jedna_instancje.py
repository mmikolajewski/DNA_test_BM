import argparse
import os
import sys
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from logika.algorytm_mrowkowy_msa import ACOParams, solve_msa


INPUT_FILE = os.path.join(PROJECT_ROOT, "dane", "dna_male_latwe_01.txt")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "wyniki")

ANTS = 10
ITERATIONS = 50
ALPHA = 1.0
BETA = 2.0
EVAPORATION = 0.1
DEPOSIT = 1.0
SEED = 1

MATCH_SCORE = 1
MISMATCH_SCORE = -1
GAP_OPEN = -2
GAP_EXTEND = -1


def read_sequences(path):
    sequences = []
    current = []
    fasta_mode = False

    with open(path, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip().upper().lstrip("\ufeff")
            if not line or line.startswith("#"):
                continue

            if line.startswith(">"):
                fasta_mode = True
                if current:
                    sequences.append("".join(current))
                    current = []
                continue

            if fasta_mode:
                current.append(line)
            else:
                sequences.append(line)

    if current:
        sequences.append("".join(current))

    return sequences


def format_alignment(alignment):
    return "\n".join(alignment)


def build_result_text(input_file, result):
    params = result["params"]
    input_name = os.path.basename(input_file)

    lines = []
    lines.append("Wynik")
    lines.append("=====")
    lines.append(f"plik = {input_name}")
    lines.append("Parametry:")
    lines.append(f"ants = {params.ants}")
    lines.append(f"iterations = {params.iterations}")
    lines.append(f"alpha = {params.alpha}")
    lines.append(f"beta = {params.beta}")
    lines.append(f"evaporation = {params.evaporation}")
    lines.append(f"deposit = {params.deposit}")
    lines.append(f"seed = {params.seed}")
    lines.append(f"match = {params.match}")
    lines.append(f"mismatch = {params.mismatch}")
    lines.append(f"gap_open = {params.gap_open}")
    lines.append(f"gap_extend = {params.gap_extend}")
    lines.append("")
    lines.append("Sekwencje:")
    lines.extend(result["sequences"])
    lines.append("")
    lines.append("Wynik:")
    lines.append(f"SP-score startowy = {result['start_score']}")
    lines.append(f"SP-score ACO = {result['best_score']}")
    lines.append(f"Poprawa = {result['improvement']}")
    lines.append(f"Czas = {result['elapsed']:.4f} s")
    lines.append("")
    lines.append("Dopasowanie startowe:")
    lines.append(format_alignment(result["start_alignment"]))
    lines.append("")
    lines.append("Najlepsze dopasowanie ACO:")
    lines.append(format_alignment(result["best_alignment"]))
    lines.append("")
    lines.append("Najlepszy wynik po kolejnych iteracjach:")
    lines.append("iteracja;SP-score")
    for iteration, score in enumerate(result["history"], start=1):
        lines.append(f"{iteration};{score}")

    return "\n".join(lines)


def safe_name(value):
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-"
    return "".join(char if char in allowed else "_" for char in value)


def save_result(output_dir, input_file, params, text):
    os.makedirs(output_dir, exist_ok=True)
    input_name = os.path.splitext(os.path.basename(input_file))[0]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = (
        f"{safe_name(input_name)}"
        f"_ants{params.ants}"
        f"_iter{params.iterations}"
        f"_evap{str(params.evaporation).replace('.', 'p')}"
        f"_seed{params.seed}"
        f"_{timestamp}.txt"
    )
    path = os.path.join(output_dir, filename)

    with open(path, "w", encoding="utf-8") as file:
        file.write(text)

    return path


def parse_args():
    parser = argparse.ArgumentParser(description="Uruchomienie ACO dla MSA sekwencji DNA.")
    parser.add_argument("--input", default=INPUT_FILE)
    parser.add_argument("--output_dir", default=OUTPUT_DIR)
    parser.add_argument("--ants", type=int, default=ANTS)
    parser.add_argument("--iterations", type=int, default=ITERATIONS)
    parser.add_argument("--alpha", type=float, default=ALPHA)
    parser.add_argument("--beta", type=float, default=BETA)
    parser.add_argument("--evaporation", type=float, default=EVAPORATION)
    parser.add_argument("--deposit", type=float, default=DEPOSIT)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--match", type=int, default=MATCH_SCORE)
    parser.add_argument("--mismatch", type=int, default=MISMATCH_SCORE)
    parser.add_argument("--gap_open", type=int, default=GAP_OPEN)
    parser.add_argument("--gap_extend", type=int, default=GAP_EXTEND)
    return parser.parse_args()


def main():
    args = parse_args()

    sequences = read_sequences(args.input)
    params = ACOParams(
        ants=args.ants,
        iterations=args.iterations,
        alpha=args.alpha,
        beta=args.beta,
        evaporation=args.evaporation,
        deposit=args.deposit,
        seed=args.seed,
        match=args.match,
        mismatch=args.mismatch,
        gap_open=args.gap_open,
        gap_extend=args.gap_extend,
    )

    result = solve_msa(sequences, params)
    text = build_result_text(args.input, result)
    path = save_result(args.output_dir, args.input, params, text)

    print("Zapisano wynik:", path)
    print("SP-score startowy:", result["start_score"])
    print("SP-score ACO:", result["best_score"])
    print("Poprawa:", result["improvement"])
    print("Czas:", f"{result['elapsed']:.4f} s")


if __name__ == "__main__":
    main()
