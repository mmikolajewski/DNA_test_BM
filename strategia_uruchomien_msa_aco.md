# Strategia uruchomien i eksperymentow MSA ACO

Ten plik opisuje, jak uruchamiac program, zeby uzyskac wyniki potrzebne do tabel, wykresow i sprawozdania. Kod programu pozostaje prosty: jedno uruchomienie daje jeden plik wynikowy, a srednie, odchylenia i wykresy liczymy pozniej w tabeli.

## 1. Cel eksperymentow

Celem eksperymentow nie jest bicie rekordow SP-score, tylko pokazanie, ze:

- algorytm ACO poprawnie dziala,
- wynik koncowy zalezy od parametrow,
- ACO poprawia wynik wzgledem rozwiazania startowego,
- testy sa wykonane na wielu instancjach, a nie na jednym pliku,
- wyniki mozna sensownie porownac i opisac.

Podstawowa miara:

- koncowy `SP-score ACO`.

Dodatkowe miary:

- `Poprawa = SP-score ACO - SP-score startowy`,
- czas dzialania,
- najlepszy wynik z wielu uruchomien,
- sredni wynik z wielu uruchomien,
- odchylenie standardowe albo opis rozrzutu.

## 2. Dane wejściowe

Uzywamy wszystkich przygotowanych plikow z katalogu `dane`.

### Male instancje

Parametry danych:

- 6 sekwencji,
- dlugosc 32,
- zakres zgodny z wymaganiem: 5-6 sekwencji, dlugosc 20-40.

Pliki:

- `dna_male_latwe_01.txt`
- `dna_male_latwe_02.txt`
- `dna_male_latwe_03.txt`
- `dna_male_srednie_01.txt`
- `dna_male_srednie_02.txt`
- `dna_male_trudne_01.txt`
- `dna_male_trudne_02.txt`

### Srednie instancje

Parametry danych:

- 8 sekwencji,
- dlugosc 60,
- zakres zgodny z wymaganiem: 6-8 sekwencji, dlugosc 40-80.

Pliki:

- `dna_srednie_latwe_01.txt`
- `dna_srednie_latwe_02.txt`
- `dna_srednie_srednie_01.txt`
- `dna_srednie_srednie_02.txt`
- `dna_srednie_trudne_01.txt`
- `dna_srednie_trudne_02.txt`

### Wieksze instancje

Parametry danych:

- 10 sekwencji,
- dlugosc 100,
- zakres zgodny z wymaganiem: 8-10 sekwencji, dlugosc 80-150.

Pliki:

- `dna_wieksze_srednie_01.txt`
- `dna_wieksze_srednie_02.txt`
- `dna_wieksze_srednie_03.txt`
- `dna_wieksze_trudne_01.txt`
- `dna_wieksze_trudne_02.txt`

Razem:

- 18 instancji,
- czyli miescimy sie w rekomendacji 15-30 instancji.

## 3. Zasada wielu uruchomien

Dla algorytmu losowego jedno uruchomienie nie wystarcza. Dlatego kazdy wariant parametrow uruchamiamy kilka razy z roznym `seed`.

Rekomendowany kompromis:

- `seed = 1, 2, 3, 4, 5`

To daje 5 uruchomien dla kazdej kombinacji parametr + instancja. W dokumencie jest przyklad 10 albo 20 uruchomien, ale 5 moze byc praktycznym minimum, jezeli czas obliczen jest duzy. W sprawozdaniu warto napisac uczciwie, ile powtorzen wykonano.

Lepszy wariant, jesli starczy czasu:

- `seed = 1..10`

## 4. Parametry bazowe wedlug klasy instancji

Czasy w dokumencie sa rekomendacja, nie sztywnym wymogiem. Trzeba dobrac parametry tak, aby algorytm mial czas optymalizowac, ale zeby caly pakiet testow byl realny.

Proponowane parametry bazowe:

| Klasa | ants | iterations | alpha | beta | evaporation |
|---|---:|---:|---:|---:|---:|
| male | 20 | 100 | 1.0 | 2.0 | 0.1 |
| srednie | 10 | 50 | 1.0 | 2.0 | 0.1 |
| wieksze | 3 | 20 | 1.0 | 2.0 | 0.1 |

Uzasadnienie:

- male instancje sa szybkie, wiec trzeba dac wiecej iteracji/mrowek,
- srednie instancje przy `ants=10`, `iterations=50` mialy czas okolo 29 s, czyli pasuja do rekomendacji,
- wieksze instancje maja wiecej sekwencji, wiec sa duzo ciezsze obliczeniowo i trzeba zaczac ostrozniej.

## 5. Testy parametrow

W sprawozdaniu powinny byc 2-3 testy parametrow. Proponuje zrobic trzy:

1. liczba mrowek,
2. liczba iteracji,
3. parowanie feromonu.

Nie stroimy wszystkiego naraz. W kazdym tescie zmieniamy jeden parametr, a reszte zostawiamy stala.

## 6. Test 1: liczba mrowek

Cel:

- sprawdzic, jak liczba mrowek wplywa na koncowy SP-score i poprawe.

Stale parametry:

- `iterations = 50`,
- `alpha = 1.0`,
- `beta = 2.0`,
- `evaporation = 0.1`.

Wartosci testowane:

- `ants = 5`
- `ants = 10`
- `ants = 20`

Zbior instancji:

- najlepiej wszystkie 18 instancji,
- jezeli czas bedzie za duzy: po 3 instancje z kazdej klasy, czyli 9 instancji.

Seed:

- minimum `1..5`,
- lepiej `1..10`, jesli starczy czasu.

Wykres:

- os X: liczba mrowek,
- os Y: srednia poprawa SP-score,
- punkt na wykresie: srednia z wielu instancji i wielu seedow.

## 7. Test 2: liczba iteracji

Cel:

- sprawdzic, czy dluzsze dzialanie poprawia wynik.

Stale parametry:

- `ants = 10`,
- `alpha = 1.0`,
- `beta = 2.0`,
- `evaporation = 0.1`.

Wartosci testowane:

- `iterations = 20`
- `iterations = 50`
- `iterations = 100`

Zbior instancji:

- najlepiej wszystkie 18 instancji,
- jezeli czas bedzie za duzy: po 3 instancje z kazdej klasy, czyli 9 instancji.

Seed:

- minimum `1..5`,
- lepiej `1..10`, jesli starczy czasu.

Wykres:

- os X: liczba iteracji,
- os Y: srednia poprawa SP-score albo sredni koncowy SP-score.

## 8. Test 3: parowanie feromonu

Cel:

- sprawdzic, czy szybkosc parowania feromonu wplywa na wynik.

Stale parametry:

- `ants = 10`,
- `iterations = 50`,
- `alpha = 1.0`,
- `beta = 2.0`.

Wartosci testowane:

- `evaporation = 0.05`
- `evaporation = 0.1`
- `evaporation = 0.2`

Zbior instancji:

- najlepiej wszystkie 18 instancji,
- jezeli czas bedzie za duzy: po 3 instancje z kazdej klasy, czyli 9 instancji.

Seed:

- minimum `1..5`.

Wykres:

- os X: parowanie feromonu,
- os Y: srednia poprawa SP-score.

## 9. Wykres zbieznosci

Do wykresu zbieznosci nie trzeba uzywac wszystkich instancji.

Wystarczy wybrac 1-3 reprezentatywne pliki, np.:

- `dna_male_srednie_01.txt`,
- `dna_srednie_srednie_01.txt`,
- `dna_wieksze_srednie_01.txt`.

Dla kazdego pliku uruchom jeden wariant parametrow, np. bazowy.

W pliku wynikowym jest sekcja:

```text
Najlepszy wynik po kolejnych iteracjach:
iteracja;SP-score
1;...
2;...
```

Wykres:

- os X: iteracja,
- os Y: najlepszy znaleziony SP-score do tej iteracji.

Opis wykresu:

- pokazywany jest najlepszy wynik globalny po kolejnych iteracjach,
- nie jest to srednia, tylko przebieg jednego reprezentatywnego uruchomienia.

## 10. Tabela wynikow

W arkuszu kalkulacyjnym przygotuj jedna glowna tabele:

| plik | klasa_rozmiaru | trudnosc | test | parametr | wartosc | ants | iterations | evaporation | seed | SP_start | SP_ACO | poprawa | czas |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|

Przyklad:

| plik | klasa_rozmiaru | trudnosc | test | parametr | wartosc | ants | iterations | evaporation | seed | SP_start | SP_ACO | poprawa | czas |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dna_male_latwe_01 | male | latwe | liczba_mrowek | ants | 10 | 10 | 50 | 0.1 | 1 | -695 | 368 | 1063 | 2.8 |

## 11. Co liczyc z tabeli

Dla kazdego testowanego parametru licz:

- sredni `SP_ACO`,
- najlepszy `SP_ACO`,
- srednia `poprawa`,
- odchylenie standardowe `SP_ACO` albo `poprawa`,
- sredni czas.

Najwazniejsze wykresy:

1. `wartosc parametru` vs `srednia poprawa SP-score`,
2. `klasa instancji` vs `sredni SP-score ACO`,
3. `iteracja` vs `najlepszy SP-score`.

## 12. Jak opisywac wykresy

Przy kazdym wykresie napisz:

- jaki byl zbior instancji,
- ile bylo uruchomien,
- co oznacza os Y,
- czy pokazujesz srednia, mediane czy najlepszy wynik.

Przyklad opisu:

```text
Wykres pokazuje srednia poprawe SP-score dla roznych wartosci parametru ants.
Wyniki policzono na 18 instancjach DNA: malych, srednich i wiekszych.
Dla kazdej instancji wykonano 5 uruchomien z seedami 1-5.
Os Y przedstawia srednia poprawe wzgledem wyniku startowego.
```

## 13. Ile wynikow to da

Wariant pelny:

- 3 testy parametrow,
- 3 wartosci w kazdym tescie,
- 18 instancji,
- 5 seedow.

Liczba uruchomien:

```text
3 * 3 * 18 * 5 = 810 uruchomien
```

To moze byc duzo.

Wariant praktyczny:

- 3 testy parametrow,
- 3 wartosci w kazdym tescie,
- 9 instancji,
- 5 seedow.

Liczba uruchomien:

```text
3 * 3 * 9 * 5 = 405 uruchomien
```

Jeszcze prostszy wariant minimalny:

- 2 testy parametrow,
- 3 wartosci w kazdym tescie,
- 9 instancji,
- 3 seedy.

Liczba uruchomien:

```text
2 * 3 * 9 * 3 = 162 uruchomienia
```

Ten wariant jest najlatwiejszy czasowo, ale slabiej wyglada eksperymentalnie.

## 14. Rekomendacja

Najlepszy kompromis:

- zrobic 3 testy parametrow,
- uzyc 9 zroznicowanych instancji,
- wykonac 5 seedow,
- dodatkowo zrobic jeden wykres zbieznosci.

Czyli:

```text
3 testy * 3 wartosci * 9 instancji * 5 seedow = 405 uruchomien
```

Do sprawozdania to juz wyglada wiarygodnie, a nadal jest prostsze niz pelny zestaw 810 uruchomien.
