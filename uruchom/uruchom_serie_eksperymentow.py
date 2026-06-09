import argparse
import csv
import os
import statistics
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from logika.algorytm_mrowkowy_msa import ACOParams, solve_msa
from uruchom_jedna_instancje import read_sequences


DATA_DIR = os.path.join(PROJECT_ROOT, "dane")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "wyniki")

ALL_INSTANCES = [
    "dna_male_latwe_01.txt",
    "dna_male_latwe_02.txt",
    "dna_male_latwe_03.txt",
    "dna_male_srednie_01.txt",
    "dna_male_srednie_02.txt",
    "dna_male_trudne_01.txt",
    "dna_male_trudne_02.txt",
    "dna_srednie_latwe_01.txt",
    "dna_srednie_latwe_02.txt",
    "dna_srednie_srednie_01.txt",
    "dna_srednie_srednie_02.txt",
    "dna_srednie_trudne_01.txt",
    "dna_srednie_trudne_02.txt",
    "dna_wieksze_srednie_01.txt",
    "dna_wieksze_srednie_02.txt",
    "dna_wieksze_srednie_03.txt",
    "dna_wieksze_trudne_01.txt",
    "dna_wieksze_trudne_02.txt",
]

PRACTICAL_INSTANCES = [
    "dna_male_latwe_01.txt",
    "dna_male_srednie_01.txt",
    "dna_male_trudne_01.txt",
    "dna_srednie_latwe_01.txt",
    "dna_srednie_srednie_01.txt",
    "dna_srednie_trudne_01.txt",
    "dna_wieksze_srednie_01.txt",
    "dna_wieksze_srednie_02.txt",
    "dna_wieksze_trudne_01.txt",
]

SMOKE_INSTANCES = [
    "dna_male_latwe_01.txt",
    "dna_srednie_latwe_01.txt",
]

QUICK_INSTANCES = [
    "dna_male_latwe_01.txt",
    "dna_male_srednie_01.txt",
    "dna_male_trudne_01.txt",
    "dna_srednie_latwe_01.txt",
    "dna_srednie_srednie_01.txt",
    "dna_srednie_trudne_01.txt",
    "dna_wieksze_srednie_01.txt",
    "dna_wieksze_srednie_02.txt",
    "dna_wieksze_trudne_01.txt",
]


def instance_info(filename):
    name = os.path.splitext(filename)[0]
    parts = name.split("_")
    size_class = parts[1] if len(parts) > 1 else ""
    difficulty = parts[2] if len(parts) > 2 else ""
    return name, size_class, difficulty


def parse_seeds(value):
    seeds = []
    for part in value.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start, end = part.split("-", 1)
            seeds.extend(range(int(start), int(end) + 1))
        else:
            seeds.append(int(part))
    return seeds


def build_experiments(instances, seeds, preset):
    experiments = []

    if preset == "quick":
        ants_values = [1, 2, 3, 5, 8]
        iteration_values = [1, 2, 3, 5, 8, 13, 20, 30]
        beta_values = [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
        base_ants = 5
        base_iterations = 13
    else:
        ants_values = [5, 10, 20]
        iteration_values = [10, 20, 50, 100]
        beta_values = [0.0, 0.5, 1.0, 2.0]
        base_ants = 10
        base_iterations = 50

    for filename in instances:
        for seed in seeds:
            for ants in ants_values:
                experiments.append({
                    "test": "liczba_mrowek",
                    "parametr": "ants",
                    "wartosc": ants,
                    "plik": filename,
                    "params": ACOParams(ants=ants, iterations=base_iterations, evaporation=0.1, seed=seed),
                })

            for iterations in iteration_values:
                experiments.append({
                    "test": "liczba_iteracji",
                    "parametr": "iterations",
                    "wartosc": iterations,
                    "plik": filename,
                    "params": ACOParams(ants=base_ants, iterations=iterations, evaporation=0.1, seed=seed),
                })

            for beta in beta_values:
                experiments.append({
                    "test": "wplyw_heurystyki",
                    "parametr": "beta",
                    "wartosc": beta,
                    "plik": filename,
                    "params": ACOParams(ants=base_ants, iterations=base_iterations, evaporation=0.1, beta=beta, seed=seed),
                })

    return experiments


def row_from_result(experiment, result):
    filename = experiment["plik"]
    instance, size_class, difficulty = instance_info(filename)
    params = experiment["params"]
    return {
        "plik": instance,
        "klasa_rozmiaru": size_class,
        "trudnosc": difficulty,
        "test": experiment["test"],
        "parametr": experiment["parametr"],
        "wartosc": experiment["wartosc"],
        "ants": params.ants,
        "iterations": params.iterations,
        "alpha": params.alpha,
        "beta": params.beta,
        "evaporation": params.evaporation,
        "seed": params.seed,
        "SP_start": result["start_score"],
        "SP_ACO": result["best_score"],
        "poprawa": result["improvement"],
        "czas": round(result["elapsed"], 4),
    }


def write_csv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()), delimiter=";")
        writer.writeheader()
        writer.writerows(rows)


def next_result_paths(output_dir):
    number = 1
    while True:
        raw_path = os.path.join(output_dir, f"tabela_eksperymenty_{number}.csv")
        summary_path = os.path.join(output_dir, f"podsumowanie_eksperymenty_{number}.csv")
        if not os.path.exists(raw_path) and not os.path.exists(summary_path):
            return raw_path, summary_path
        number += 1


def summarize(rows):
    groups = {}
    for row in rows:
        key = (row["test"], row["parametr"], row["wartosc"], row["klasa_rozmiaru"])
        groups.setdefault(key, []).append(row)

    summary_rows = []
    for (test, parametr, wartosc, size_class), items in sorted(groups.items()):
        scores = [float(item["SP_ACO"]) for item in items]
        improvements = [float(item["poprawa"]) for item in items]
        times = [float(item["czas"]) for item in items]
        summary_rows.append({
            "test": test,
            "parametr": parametr,
            "wartosc": wartosc,
            "klasa_rozmiaru": size_class,
            "liczba_uruchomien": len(items),
            "sredni_SP_ACO": round(statistics.mean(scores), 4),
            "najlepszy_SP_ACO": max(scores),
            "odchylenie_SP_ACO": round(statistics.stdev(scores), 4) if len(scores) > 1 else 0.0,
            "srednia_poprawa": round(statistics.mean(improvements), 4),
            "odchylenie_poprawa": round(statistics.stdev(improvements), 4) if len(improvements) > 1 else 0.0,
            "sredni_czas": round(statistics.mean(times), 4),
        })

    return summary_rows


def choose_instances(profile):
    if profile == "all":
        return ALL_INSTANCES
    if profile == "practical":
        return PRACTICAL_INSTANCES
    if profile == "quick":
        return QUICK_INSTANCES
    return SMOKE_INSTANCES


def main():
    parser = argparse.ArgumentParser(description="Uruchamia eksperymenty MSA ACO i zapisuje tabele CSV.")
    parser.add_argument("--data_dir", default=DATA_DIR)
    parser.add_argument("--output_dir", default=OUTPUT_DIR)
    parser.add_argument("--profile", choices=["smoke", "quick", "practical", "all"], default="smoke")
    parser.add_argument("--preset", choices=["quick", "normal"], default="normal")
    parser.add_argument("--seeds", default="1", help="Np. 1 albo 1-5 albo 1,2,3.")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)
    instances = choose_instances(args.profile)
    seeds = parse_seeds(args.seeds)
    preset = "quick" if args.profile in ("smoke", "quick") else args.preset
    experiments = build_experiments(instances, seeds, preset)

    raw_path, summary_path = next_result_paths(args.output_dir)

    rows = []
    for idx, experiment in enumerate(experiments, start=1):
        input_path = os.path.join(args.data_dir, experiment["plik"])
        print(f"[{idx}/{len(experiments)}] {experiment['test']} {experiment['parametr']}={experiment['wartosc']} {experiment['plik']} seed={experiment['params'].seed}")
        sequences = read_sequences(input_path)
        result = solve_msa(sequences, experiment["params"])
        rows.append(row_from_result(experiment, result))
        write_csv(raw_path, rows)

    write_csv(summary_path, summarize(rows))
    print(f"Zapisano tabele surowa: {raw_path}")
    print(f"Zapisano podsumowanie: {summary_path}")


if __name__ == "__main__":
    main()
