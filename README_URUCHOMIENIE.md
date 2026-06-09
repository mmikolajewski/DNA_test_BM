# Uruchomienie projektu MSA ACO

## Jedno uruchomienie

Uruchamia algorytm dla jednego pliku z danymi i zapisuje wynik tekstowy w folderze `wyniki`.

```powershell
python .\uruchom\uruchom_jedna_instancje.py --input .\dane\dna_male_latwe_01.txt --ants 10 --iterations 50 --seed 1
```

Parametry mozna zmieniac w komendzie, np. `--ants`, `--iterations`, `--alpha`, `--beta`, `--evaporation`, `--seed`.

## Seria eksperymentow

Uruchamia wiele testow dla zestawu instancji i zapisuje dwa pliki CSV w folderze `wyniki`: tabele surowa oraz podsumowanie.

```powershell
python .\uruchom\uruchom_serie_eksperymentow.py --profile all --preset quick --seeds 1-2
```

Zakres badanych parametrow jest ustawiony w pliku `uruchom/uruchom_serie_eksperymentow.py`, w funkcji `build_experiments`.
Dla `--preset quick` testowane sa m.in. liczba mrowek, liczba iteracji oraz parametr `beta`.
W komendzie wybiera sie glownie zestaw danych (`--profile`), wariant ustawien (`--preset`) i ziarna losowania (`--seeds`).

Po uruchomieniu powstaja pliki w stylu:

```text
tabela_eksperymenty_1.csv
podsumowanie_eksperymenty_1.csv
```

Przy kolejnym uruchomieniu numer zwieksza sie automatycznie, np. `_2`, `_3`.

## Wykresy

Generuje jeden plik PNG z wykresami na podstawie pliku podsumowania.

```powershell
py -3.12 .\uruchom\generuj_wykresy.py --summary .\wyniki\podsumowanie_eksperymenty_1.csv
```

Parametr `--summary` wskazuje plik CSV, na podstawie ktorego maja powstac wykresy.
Jesli eksperyment zapisal np. `podsumowanie_eksperymenty_3.csv`, to w komendzie trzeba podac wlasnie ten plik.

Po uruchomieniu powstaje plik w stylu:

```text
wykresy_eksperymenty_1.png
```
