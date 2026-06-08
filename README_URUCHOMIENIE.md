# Uruchomienie projektu MSA ACO

## Struktura

```text
logika/
  algorytm_mrowkowy_msa.py

uruchom/
  uruchom_jedna_instancje.py
  uruchom_serie_eksperymentow.py
  generuj_wykresy.py
  generuj_dane_dna.py
  pokaz_wynik.py

dane/
wyniki/
inne/
```

Folder `logika` zawiera wlasciwy algorytm.
Folder `uruchom` zawiera skrypty do uruchamiania programu.

## Jedno uruchomienie

```powershell
python .\uruchom\uruchom_jedna_instancje.py --input .\dane\dna_male_latwe_01.txt --ants 10 --iterations 50 --seed 1
```

## Seria eksperymentow

```powershell
python .\uruchom\uruchom_serie_eksperymentow.py --profile quick --seeds 1-2
```

Powstaja dwa pliki CSV w folderze `wyniki`:

- `tabela_eksperymenty_1.csv`,
- `podsumowanie_eksperymenty_1.csv`.

Przy kolejnym uruchomieniu numer zwiekszy sie automatycznie, np. `_2`, `_3`.

## Wykresy

```powershell
py -3.12 .\uruchom\generuj_wykresy.py --summary .\wyniki\podsumowanie_eksperymenty_1.csv
```

Powstaje jeden plik PNG z wykresami, np. `wykresy_eksperymenty_1.png`.

## Generowanie danych DNA

```powershell
python .\uruchom\generuj_dane_dna.py
```
