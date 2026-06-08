# Wymagania projektu MSA ACO na ocene 4-4.5

Ten plik opisuje praktyczne minimum dla prostego projektu studenckiego: metoda mrowkowa ACO dla problemu MSA na sekwencjach DNA. Program nie musi byc rozbudowanym systemem do automatycznej analizy statystycznej. Ma byc poprawny, czytelny i latwy do wytlumaczenia.

## 1. Kod programu

### Wejscie i dane

- [x] Program przyjmuje zestaw sekwencji DNA z pliku.
- [x] Program obsluguje kilka sekwencji, nie tylko dwie.
- [x] Sekwencje moga miec rozne dlugosci.
- [x] Program nie zaklada jednej stalej liczby sekwencji.
- [x] Program nie zaklada jednej stalej dlugosci sekwencji.
- [x] Przygotowano kilka plikow testowych w katalogu `dane`.

### Reprezentacja rozwiazania

- [x] Dopasowanie jest reprezentowane jako lista sekwencji z lukami `-`.
- [x] Kazdy wiersz dopasowania zachowuje oryginalna kolejnosc liter.
- [x] Program sprawdza poprawnosc dopasowania.
- [x] Program usuwa lub nie tworzy kolumn skladajacych sie z samych luk.

### Funkcja celu

- [x] Program liczy jakosc dopasowania metoda sum-of-pairs, czyli SP-score.
- [x] Funkcja celu jest maksymalizowana.
- [x] Uzyta jest prosta punktacja dla DNA:
  - [x] match: `+1`,
  - [x] mismatch: `-1`,
  - [x] gap open: `-2`,
  - [x] gap extend: `-1`,
  - [x] gap vs gap: `0`.
- [x] Program wypisuje i zapisuje koncowy SP-score.

### Algorytm mrowkowy ACO

- [x] Zaimplementowana jest metoda ACO, a nie samo losowe dopasowanie.
- [x] Program uzywa wielu mrowek.
- [x] Kazda mrowka buduje wlasne dopasowanie.
- [x] Mrowka buduje dopasowanie kolumna po kolumnie.
- [x] Istnieje slownik feromonu.
- [x] Wybor ruchu zalezy od feromonu.
- [x] Wybor ruchu zalezy od prostej heurystyki lokalnej.
- [x] Program ma parowanie feromonu.
- [x] Program dodaje feromon po dobrych rozwiazaniach.
- [x] Program zapamietuje najlepsze znalezione dopasowanie.
- [x] Program dziala przez zadana liczbe iteracji.

### Parametry

- [x] Mozna zmienic liczbe mrowek.
- [x] Mozna zmienic liczbe iteracji.
- [x] Mozna zmienic `alpha`, czyli wplyw feromonu.
- [x] Mozna zmienic `beta`, czyli wplyw heurystyki.
- [x] Mozna zmienic parowanie feromonu.
- [x] Mozna zmienic ziarno losowania `seed`.
- [x] Parametry mozna zmieniac w pliku uruchomieniowym albo przez argumenty programu.
- [ ] Parametry beda opisane w sprawozdaniu.

### Wyniki

- [x] Program zapisuje wynik do pliku w katalogu `wyniki`.
- [x] Program zapisuje sekwencje wejsciowe.
- [x] Program zapisuje parametry uruchomienia.
- [x] Program zapisuje wynik startowy.
- [x] Program zapisuje wynik po ACO.
- [x] Program zapisuje poprawe wzgledem wyniku startowego.
- [x] Program zapisuje czas dzialania.
- [x] Program zapisuje najlepsze dopasowanie.
- [x] Program zapisuje przebieg najlepszego wyniku po iteracjach.

## 2. Eksperymenty do wykonania recznie

Program nie musi sam liczyc srednich, odchylen ani tworzyc wykresow. Wystarczy uruchamiac go wiele razy, zapisywac wyniki i potem samodzielnie przeniesc je do tabeli w arkuszu albo sprawozdaniu.

### Dane testowe

- [x] Przygotowano wiecej niz jeden zestaw sekwencji.
- [x] Przygotowano male instancje.
- [x] Przygotowano srednie instancje.
- [x] Przygotowano trudniejsze instancje.
- [x] Przygotowano wieksze instancje jako opcjonalne testy.
- [x] Przygotowano lacznie 18 instancji: male, srednie i wieksze.
- [ ] W sprawozdaniu bedzie opisane, jak przygotowano dane.

### Minimalny plan eksperymentow

- [ ] Uruchomic program kilka razy dla tych samych parametrow, zmieniajac `seed`.
- [ ] Sprawdzic wplyw liczby mrowek, np. `5`, `10`, `20`.
- [ ] Sprawdzic wplyw liczby iteracji, np. `20`, `50`, `100`.
- [ ] Opcjonalnie sprawdzic parowanie feromonu, np. `0.05`, `0.1`, `0.2`.
- [ ] Dla kazdego testu zmieniac jeden parametr, a reszte zostawic stala.
- [ ] Test parametru wykonac na kilku/kilkunastu instancjach, nie na jednej.
- [ ] Wyniki wpisac do wlasnej tabeli.
- [ ] Na podstawie tabeli przygotowac prosty wykres albo porownanie.

### Co zapisac w tabeli

- [ ] Nazwa pliku danych.
- [ ] Liczba mrowek.
- [ ] Liczba iteracji.
- [ ] Parowanie feromonu.
- [ ] Seed.
- [ ] SP-score startowy.
- [ ] SP-score ACO.
- [ ] Poprawa.
- [ ] Czas dzialania.

### Miary w sprawozdaniu

- [ ] Pokazac koncowy SP-score.
- [ ] Pokazac poprawe wzgledem wyniku startowego.
- [ ] Pokazac najlepszy wynik z kilku uruchomien.
- [ ] Dobrze byloby pokazac srednia z kilku uruchomien.
- [ ] Odchylenie standardowe jest mile widziane, ale nie musi byc liczone przez program.

## 3. Sprawozdanie

### Opis problemu

- [ ] Wyjasnic, czym jest MSA.
- [ ] Wyjasnic, po co wstawia sie luki `-`.
- [ ] Wyjasnic, czym jest SP-score.
- [ ] Podac uzyta punktacje.
- [ ] Wyjasnic, ze celem jest maksymalizacja SP-score.

### Opis algorytmu

- [ ] Wyjasnic idee algorytmu mrowkowego.
- [ ] Opisac, co oznacza mrowka w tym projekcie.
- [ ] Opisac, jaki ruch wykonuje mrowka.
- [ ] Opisac, gdzie przechowywany jest feromon.
- [ ] Opisac, jak dziala prosta heurystyka lokalna.
- [ ] Opisac parowanie i dodawanie feromonu.
- [ ] Opisac warunek stopu, czyli liczbe iteracji.

### Czesc eksperymentalna

- [ ] Opisac uzyte pliki danych.
- [ ] Pokazac tabele wynikow.
- [ ] Pokazac 2-3 proste testy parametrow.
- [ ] Napisac, ktore parametry daly lepsze wyniki.
- [ ] Napisac krotkie wnioski.

## 4. Minimalny zakres na 4-4.5

- [x] Dzialajacy program dla sekwencji DNA.
- [x] Poprawna funkcja celu SP-score.
- [x] Dzialajaca metaheurystyka ACO.
- [x] Mozliwosc zmiany parametrow ACO.
- [x] Kilka/kilkanascie instancji testowych.
- [ ] Reczne wykonanie serii uruchomien.
- [ ] 2-3 proste testy parametrow.
- [ ] Tabela wynikow.
- [ ] Prosty wykres albo porownanie tabelaryczne.
- [ ] Sprawozdanie z opisem problemu, algorytmu i wynikow.

## Najwazniejsza mysl

Program ma pokazac, ze rozumiesz MSA i ACO: mrówki buduja dopasowania, wynik jest oceniany przez SP-score, a feromon kieruje kolejnymi wyborami. Kod powinien byc prosty i czytelny, a statystyki oraz wykresy mozna przygotowac recznie na podstawie zapisanych wynikow.
