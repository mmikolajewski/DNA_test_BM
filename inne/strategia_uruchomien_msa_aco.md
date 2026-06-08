# Strategia eksperymentow MSA ACO

Ten plan ma pokazac sensowna metodyke, a nie bicie rekordow. Najwazniejsze jest, zeby nie oceniac algorytmu na jednej instancji i nie wyciagac wnioskow z pojedynczego uruchomienia.

Kod moze byc prosty. Wyniki zbieramy do tabel CSV, a srednie, odchylenia i wykresy przygotowujemy na podstawie tabel.

## 1. Co chcemy pokazac

W sprawozdaniu chcemy pokazac, ze:

- algorytm ACO dziala dla problemu MSA,
- wynik jest oceniany funkcja celu `SP-score`,
- ACO poprawia wynik wzgledem rozwiazania startowego,
- parametry algorytmu maja wplyw na wynik,
- testy sa wykonane na kilku roznych instancjach, a nie na jednej,
- wyniki da sie opisac i wyciagnac z nich proste wnioski.

Nie trzeba udowadniac, ze algorytm znajduje najlepsze mozliwe dopasowania.

## 2. Dane testowe

Dane sa podzielone na trzy klasy rozmiaru:

| Klasa | Liczba sekwencji | Dlugosc sekwencji | Wymagany zakres |
|---|---:|---:|---|
| male | 6 | 32 | 5-6 sekwencji, dlugosc 20-40 |
| srednie | 8 | 60 | 6-8 sekwencji, dlugosc 40-80 |
| wieksze | 10 | 100 | 8-10 sekwencji, dlugosc 80-150 |

Lacznie przygotowano 18 instancji, czyli miescimy sie w zalecanym zakresie 15-30 instancji.

Instancje maja tez rozne poziomy podobienstwa:

- `latwe` - sekwencje bardzo podobne,
- `srednie` - umiarkowana liczba roznic,
- `trudne` - najwiecej roznic.

## 3. Glowne miary

W kazdym uruchomieniu zapisujemy:

- `SP_start` - wynik rozwiazania startowego,
- `SP_ACO` - wynik po algorytmie ACO,
- `poprawa = SP_ACO - SP_start`,
- `czas`,
- parametry uruchomienia.

W tabelach podsumowujacych liczymy:

- sredni `SP_ACO`,
- najlepszy `SP_ACO`,
- odchylenie standardowe `SP_ACO`,
- srednia poprawe,
- sredni czas.

Najwazniejsza miara do wykresow:

- srednia poprawa wzgledem rozwiazania startowego.

Jest ona wygodna, bo rozne instancje moga miec rozne skale SP-score.

## 4. Ile uruchomien robimy

Najlepszy praktyczny kompromis:

- 6 instancji do testow parametrow,
- 3 uruchomienia kazdego wariantu, czyli `seed = 1, 2, 3`,
- 3 testowane parametry,
- 3 wartosci dla kazdego parametru.

Liczba uruchomien:

```text
6 instancji * 3 seedy * 3 testy * 3 wartosci = 162 uruchomienia
```

To jest wystarczajace, zeby pokazac metodyke i zrobic sensowne wykresy, a jednoczesnie nie liczyc wszystkiego godzinami.

Jesli bedzie czas, mozna zwiekszyc liczbe seedow do 5:

```text
6 instancji * 5 seedow * 3 testy * 3 wartosci = 270 uruchomien
```

W sprawozdaniu trzeba uczciwie napisac, ile bylo uruchomien.

## 5. Etap 1: testy parametrow

Do testow parametrow uzywamy profilu `quick`.

Komenda:

```powershell
python .\msa_eksperymenty_tabela.py --profile quick --seeds 1-3
```

Ten etap tworzy:

- `tabela_eksperymenty_quick_....csv`,
- `podsumowanie_eksperymenty_quick_....csv`.

Profil `quick` uzywa 6 instancji:

- `dna_male_latwe_01.txt`,
- `dna_male_srednie_01.txt`,
- `dna_male_trudne_01.txt`,
- `dna_srednie_latwe_01.txt`,
- `dna_srednie_srednie_01.txt`,
- `dna_srednie_trudne_01.txt`.

Czyli mamy:

- male i srednie instancje,
- latwe, srednie i trudne przypadki,
- wiecej niz jedna instancje.

To jest dobry zestaw do strojenia parametrow, bo jest krotszy niz pelny zestaw, ale nadal zroznicowany.

## 6. Test 1: liczba mrowek

Cel:

- sprawdzic, czy wiecej mrowek poprawia wynik.

Wartosci:

```text
ants = 3
ants = 5
ants = 10
```

Stale parametry:

```text
iterations = 20
alpha = 1.0
beta = 2.0
evaporation = 0.1
```

Wykres:

- os X: liczba mrowek,
- os Y: srednia poprawa SP-score,
- wartosc na wykresie: srednia z kilku instancji i seedow.

Mozliwy wniosek:

- wieksza liczba mrowek daje wiecej kandydackich rozwiazan, ale zwieksza czas obliczen.

## 7. Test 2: liczba iteracji

Cel:

- sprawdzic, czy dluzsze dzialanie poprawia wynik.

Wartosci:

```text
iterations = 10
iterations = 20
iterations = 40
```

Stale parametry:

```text
ants = 5
alpha = 1.0
beta = 2.0
evaporation = 0.1
```

Wykres:

- os X: liczba iteracji,
- os Y: srednia poprawa SP-score albo sredni `SP_ACO`.

Mozliwy wniosek:

- wiecej iteracji daje algorytmowi wiecej czasu na aktualizacje feromonu, ale wzrost jakosci moze po pewnym czasie spowalniac.

## 8. Test 3: parowanie feromonu

Cel:

- sprawdzic, jak szybkosc parowania feromonu wplywa na wynik.

Wartosci:

```text
evaporation = 0.05
evaporation = 0.1
evaporation = 0.2
```

Stale parametry:

```text
ants = 5
iterations = 20
alpha = 1.0
beta = 2.0
```

Wykres:

- os X: wspolczynnik parowania,
- os Y: srednia poprawa SP-score.

Mozliwy wniosek:

- zbyt male parowanie moze zbyt mocno utrwalac stare decyzje,
- zbyt duze parowanie moze utrudniac wykorzystanie dobrych ruchow z poprzednich iteracji.

## 9. Etap 2: porownanie klas instancji

Po Etapie 1 mozna pokazac osobny wykres dla klas instancji.

Wariant prosty:

- uzyc wynikow z `podsumowanie_eksperymenty_quick_....csv`,
- porownac klasy `male` i `srednie`.

Wariant lepszy, jesli starczy czasu:

```powershell
python .\msa_eksperymenty_tabela.py --profile practical --preset quick --seeds 1-3
```

Ten etap uzywa 9 instancji:

- 3 male,
- 3 srednie,
- 3 wieksze.

Liczba uruchomien:

```text
9 instancji * 3 seedy * 3 testy * 3 wartosci = 243 uruchomienia
```

Ten etap jest lepszy do pokazania roznic miedzy klasami `male`, `srednie`, `wieksze`, ale moze trwac dluzej.

Wykresy:

- klasa instancji vs srednia poprawa,
- klasa instancji vs sredni czas,
- trudnosc instancji vs sredni `SP_ACO`.

Mozliwy wniosek:

- wieksze instancje sa wolniejsze,
- trudniejsze instancje moga miec nizszy wynik lub mniejsza poprawe,
- czas rosnie wraz z liczba sekwencji i dlugoscia.

## 10. Etap 3: wykres zbieznosci

Wykres zbieznosci robimy z pojedynczego pliku wynikowego, bo pokazuje przebieg jednego uruchomienia.

Przykladowa komenda:

```powershell
python .\msa_run.py --input .\dane\dna_srednie_srednie_01.txt --ants 10 --iterations 50 --seed 1
```

W pliku wynikowym bierzemy sekcje:

```text
Najlepszy wynik po kolejnych iteracjach:
iteracja;SP-score
```

Wykres:

- os X: iteracja,
- os Y: najlepszy SP-score znaleziony do danej iteracji.

Opis:

- to nie jest srednia,
- to jest przebieg jednego reprezentatywnego uruchomienia.

## 11. Jakie wykresy pokazac w sprawozdaniu

Wystarczy pokazac 4 proste wykresy:

1. liczba mrowek vs srednia poprawa SP-score,
2. liczba iteracji vs srednia poprawa SP-score,
3. parowanie feromonu vs srednia poprawa SP-score,
4. klasa instancji vs sredni czas albo srednia poprawa.

Opcjonalnie:

5. wykres zbieznosci po iteracjach.

Nie trzeba robic bardzo wielu wykresow. Lepiej zrobic mniej, ale dobrze opisanych.

## 12. Co napisac przy kazdym wykresie

Przy kazdym wykresie trzeba podac:

- jaki byl zbior instancji,
- ile bylo uruchomien,
- co oznacza os Y,
- czy pokazano srednia, najlepszy wynik czy pojedynczy przebieg.

Przyklad opisu:

```text
Wykres pokazuje srednia poprawe SP-score dla roznych wartosci parametru ants.
Wyniki policzono dla 6 instancji DNA i 3 seedow, czyli dla 18 uruchomien dla kazdej wartosci parametru.
Os Y oznacza srednia poprawe wzgledem rozwiazania startowego.
Pokazana wartosc jest srednia, a nie najlepszy pojedynczy wynik.
```

## 13. Co jest wystarczajace do sprawozdania

Wystarczajacy i sensowny zestaw:

- Etap 1: `quick`, `seeds 1-3`,
- 3 testy parametrow,
- 3 wykresy parametr vs srednia poprawa,
- tabela podsumowujaca: sredni wynik, najlepszy wynik, odchylenie, srednia poprawa, czas,
- 1 wykres klas instancji,
- 1 wykres zbieznosci.

To pokazuje:

- poprawna implementacje,
- wplyw parametrow,
- testy na wielu instancjach,
- powtarzalnosc przez rozne seedy,
- umiejetnosc wyciagania wnioskow.

Etap 2 jest dodatkowy i warto go zrobic, jezeli czas pozwoli.
