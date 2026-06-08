import argparse
import os


def main():
    parser = argparse.ArgumentParser(description="Wczytaj i wyswietl plik wynikowy MSA ACO.")
    parser.add_argument("--result", required=True, help="Sciezka do pliku wynikowego.")
    args = parser.parse_args()

    if not os.path.exists(args.result):
        print(f"Blad: plik nie istnieje: {args.result}")
        return

    with open(args.result, "r", encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
