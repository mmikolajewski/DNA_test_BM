# Plan eksperymentow MSA ACO

Ten plan jest zgodny z wytyczna, zeby nie oceniac parametrow na jednej instancji. Program nadal uruchamia sie pojedynczo, a wyniki wpisuje sie recznie do tabeli.

## Zestaw instancji

Do testow parametrow uzyj malego, ale zroznicowanego zbioru:

- male instancje: `dna_male_latwe_01`, `dna_male_latwe_02`, `dna_male_latwe_03`, `dna_male_srednie_01`, `dna_male_srednie_02`, `dna_male_trudne_01`, `dna_male_trudne_02`
- srednie instancje: `dna_srednie_latwe_01`, `dna_srednie_latwe_02`, `dna_srednie_srednie_01`, `dna_srednie_srednie_02`, `dna_srednie_trudne_01`, `dna_srednie_trudne_02`
- wieksze instancje: `dna_wieksze_srednie_01`, `dna_wieksze_srednie_02`, `dna_wieksze_srednie_03`, `dna_wieksze_trudne_01`, `dna_wieksze_trudne_02`

Razem daje to 18 instancji. Kazda klasa ma co najmniej 5 instancji, czyli miesci sie w rekomendacji 15-30 instancji lacznie.

Zakresy danych:

- male: 6 sekwencji, dlugosc 32,
- srednie: 8 sekwencji, dlugosc 60,
- wieksze: 10 sekwencji, dlugosc 100.

## Test 1: liczba mrowek

Stale parametry: `iterations = 50`, `alpha = 1.0`, `beta = 2.0`, `evaporation = 0.1`.

Sprawdz:

- `ants = 5`
- `ants = 10`
- `ants = 20`

## Test 2: liczba iteracji

Stale parametry: `ants = 10`, `alpha = 1.0`, `beta = 2.0`, `evaporation = 0.1`.

Sprawdz:

- `iterations = 20`
- `iterations = 50`
- `iterations = 100`

## Test 3: parowanie feromonu

Stale parametry: `ants = 10`, `iterations = 50`, `alpha = 1.0`, `beta = 2.0`.

Sprawdz:

- `evaporation = 0.05`
- `evaporation = 0.1`
- `evaporation = 0.2`

## Co wpisywac do tabeli

Dla kazdego uruchomienia zapisz:

- nazwa pliku danych,
- testowany parametr i jego wartosc,
- liczba mrowek,
- liczba iteracji,
- parowanie,
- seed,
- SP-score startowy,
- SP-score ACO,
- poprawa,
- czas.

W sprawozdaniu nie wyciagaj wniosku z jednej instancji. Dla danej wartosci parametru porownuj wynik na kilku/kilkunastu instancjach.
