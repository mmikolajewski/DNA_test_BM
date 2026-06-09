import argparse
import csv
import math
import os
import re
from collections import defaultdict

import matplotlib.pyplot as plt


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "wyniki")


def read_rows(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file, delimiter=";"))


def as_float(value):
    return float(str(value).replace(",", "."))


def group_average(rows, key_field, value_field):
    groups = defaultdict(list)
    for row in rows:
        groups[row[key_field]].append(as_float(row[value_field]))
    return {key: sum(values) / len(values) for key, values in groups.items() if values}


def sorted_items(data):
    def sort_key(item):
        key, _ = item
        try:
            return as_float(key)
        except ValueError:
            return key

    return sorted(data.items(), key=sort_key)


def parameter_label(test_name):
    labels = {
        "liczba_iteracji": "Liczba iteracji",
        "liczba_mrowek": "Liczba mrowek",
        "wplyw_heurystyki": "Parametr beta",
    }
    return labels.get(test_name, test_name)


def collect_charts(rows):
    charts = []

    for test_name in sorted({row["test"] for row in rows}):
        filtered = [row for row in rows if row["test"] == test_name]
        x_label = parameter_label(test_name)
        charts.append(
            (
                "line",
                f"{x_label} vs srednia poprawa SP-score",
                x_label,
                "Srednia poprawa SP-score",
                group_average(filtered, "wartosc", "srednia_poprawa"),
            )
        )
        charts.append(
            (
                "line",
                f"{x_label} vs sredni koncowy SP-score",
                x_label,
                "Sredni koncowy SP-score",
                group_average(filtered, "wartosc", "sredni_SP_ACO"),
            )
        )

    charts.append(
        (
            "bar",
            "Klasa instancji vs srednia poprawa SP-score",
            "Klasa instancji",
            "Srednia poprawa SP-score",
            group_average(rows, "klasa_rozmiaru", "srednia_poprawa"),
        )
    )
    charts.append(
        (
            "bar",
            "Klasa instancji vs sredni czas dzialania",
            "Klasa instancji",
            "Sredni czas [s]",
            group_average(rows, "klasa_rozmiaru", "sredni_czas"),
        )
    )

    return charts


def save_charts(charts, output_path):
    columns = 2
    rows_count = math.ceil(len(charts) / columns)
    figure, axes = plt.subplots(rows_count, columns, figsize=(12, max(5, rows_count * 3.4)))
    axes = axes.flatten() if hasattr(axes, "flatten") else [axes]

    for axis, (chart_type, title, xlabel, ylabel, data) in zip(axes, charts):
        items = sorted_items(data)
        labels = [key for key, _ in items]
        values = [value for _, value in items]

        if chart_type == "line":
            axis.plot(labels, values, marker="o")
        else:
            bars = axis.bar(labels, values)

            for bar, value in zip(bars, values):
                axis.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height(),
                    f"{value:.2f}",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                )

        axis.set_title(title, fontsize=10)
        axis.set_xlabel(xlabel)
        axis.set_ylabel(ylabel)
        axis.grid(axis="y", linestyle="--", alpha=0.35)

        if chart_type == "line":
            for label, value in zip(labels, values):
                axis.annotate(f"{value:.2f}", (label, value), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)

    for axis in axes[len(charts) :]:
        axis.axis("off")

    figure.tight_layout()
    figure.savefig(output_path, dpi=160)
    plt.close(figure)


def make_charts(summary_path, output_dir):
    rows = read_rows(summary_path)
    os.makedirs(output_dir, exist_ok=True)

    summary_name = os.path.basename(summary_path)
    match = re.match(r"podsumowanie_eksperymenty_(\d+)\.csv$", summary_name)
    if match:
        output_name = f"wykresy_eksperymenty_{match.group(1)}.png"
    else:
        prefix = os.path.splitext(summary_name)[0]
        output_name = f"{prefix}_wykresy.png"

    output_path = os.path.join(output_dir, output_name)
    save_charts(collect_charts(rows), output_path)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Generuje wykresy PNG z podsumowania eksperymentow MSA ACO.")
    parser.add_argument("--summary", required=True, help="Plik podsumowanie_eksperymenty_....csv")
    parser.add_argument("--output_dir", default=OUTPUT_DIR)
    args = parser.parse_args()

    output_path = make_charts(args.summary, args.output_dir)
    print("Zapisano wykresy:")
    print(output_path)


if __name__ == "__main__":
    main()
