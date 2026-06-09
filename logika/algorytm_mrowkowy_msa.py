import itertools
import random
import time
from dataclasses import dataclass


@dataclass
class ACOParams:
    ants: int = 10
    iterations: int = 50
    alpha: float = 1.0
    beta: float = 2.0
    evaporation: float = 0.1
    deposit: float = 1.0
    seed: int = 1
    match: int = 1
    mismatch: int = -1
    gap_open: int = -2
    gap_extend: int = -1


# Tutaj dopisalem sprawdzanie czy parametry algorytmu maja sens przed startem liczenia
def validate_params(params):
    if params.ants < 1:
        raise ValueError("Liczba mrowek musi byc dodatnia.")
    if params.iterations < 1:
        raise ValueError("Liczba iteracji musi byc dodatnia.")
    if params.evaporation < 0 or params.evaporation >= 1:
        raise ValueError("Parowanie feromonu musi byc w zakresie [0, 1).")
    if params.alpha < 0 or params.beta < 0:
        raise ValueError("Alpha i beta nie moga byc ujemne.")


# Tutaj dopisalem sprawdzanie wejscia zeby bylo poprawne DNA i co najmniej dwie sekwencje
def validate_sequences(sequences):
    if len(sequences) < 2:
        raise ValueError("Potrzeba co najmniej 2 sekwencji.")

    allowed = set("ACGT")
    for seq in sequences:
        if not seq:
            raise ValueError("Sekwencja nie moze byc pusta.")
        invalid = set(seq) - allowed
        if invalid:
            raise ValueError(f"Niepoprawne znaki DNA: {sorted(invalid)}")


# Ta funkcja sprawdzala czy dopasowanie dalej bylo poprawne po dodaniu luk
def validate_alignment(sequences, alignment):
    widths = {len(row) for row in alignment}
    if len(widths) != 1:
        raise ValueError("Wiersze dopasowania maja rozne dlugosci.")

    for original, aligned in zip(sequences, alignment):
        if aligned.replace("-", "") != original:
            raise ValueError("Dopasowanie zmienilo kolejnosc liter w sekwencji.")

    for col in range(len(alignment[0])):
        if all(row[col] == "-" for row in alignment):
            raise ValueError("Dopasowanie zawiera kolumne z samych luk.")


# Tutaj funkcja liczy wynik dla jednej pary sekwencji w gotowym dopasowaniu
def score_pair(row_a, row_b, params):
    score = 0
    previous_was_gap = False

    for a, b in zip(row_a, row_b):
        if a == "-" and b == "-":
            previous_was_gap = False
            continue

        if a == "-" or b == "-":
            score += params.gap_extend if previous_was_gap else params.gap_open
            previous_was_gap = True
            continue

        previous_was_gap = False
        score += params.match if a == b else params.mismatch

    return score


# Tutaj funkcja sumuje wyniki wszystkich par czyli klasyczny SP-score dla calego dopasowania
def score_alignment(alignment, params):
    # SP-score: sumujemy wyniki wszystkich par sekwencji
    total = 0
    for i in range(len(alignment)):
        for j in range(i + 1, len(alignment)):
            total += score_pair(alignment[i], alignment[j], params)
    return total


# Czasem po budowaniu dopasowania mogla wyjsc kolumna z samych luk wiec tu dopisalem usuwanie
def remove_empty_columns(alignment):
    good_columns = []
    for col in range(len(alignment[0])):
        if any(row[col] != "-" for row in alignment):
            good_columns.append(col)

    return ["".join(row[col] for col in good_columns) for row in alignment]


# To bylo losowe dopasowanie startowe glownie po to zeby miec punkt odniesienia do poprawy
def random_start_alignment(sequences, seed):
    # Losowe poprawne dopasowanie sluzylo tylko jako punkt odniesienia
    rng = random.Random(seed)
    positions = [0] * len(sequences)
    lengths = [len(seq) for seq in sequences]
    alignment = [""] * len(sequences)

    while any(positions[i] < lengths[i] for i in range(len(sequences))):
        unfinished = [i for i in range(len(sequences)) if positions[i] < lengths[i]]
        move_size = rng.randint(1, len(unfinished))
        move = set(rng.sample(unfinished, move_size))

        for i in range(len(sequences)):
            if i in move:
                alignment[i] += sequences[i][positions[i]]
                positions[i] += 1
            else:
                alignment[i] += "-"

    return remove_empty_columns(alignment)


# Tutaj zaznaczylem mozliwe ruchy mrowki czyli ktore sekwencje dadza litere w kolejnej kolumnie
def possible_moves(positions, lengths):
    # Ruch mrowki oznacza wybor sekwencji z ktorych pobierana jest kolejna litera
    # Pozostale sekwencje dostawaly w tej kolumnie luke '-'
    unfinished = [i for i in range(len(lengths)) if positions[i] < lengths[i]]
    moves = []

    for size in range(1, len(unfinished) + 1):
        for combo in itertools.combinations(unfinished, size):
            moves.append(combo)

    return moves


# Z wybranego ruchu funkcja robi jedna kolumne dopasowania: litera albo luka
def move_to_column(sequences, positions, move):
    column = []
    for i in range(len(sequences)):
        if i in move:
            column.append(sequences[i][positions[i]])
        else:
            column.append("-")
    return column


# Prosta ocena lokalna kolumny zeby mrowka wolala sensowne kolumny zamiast calkiem losowych
def column_heuristic(column, params):
    # Prosta heurystyka lepsze byly kolumny z duza liczba zgodnych liter
    score = 0
    for i in range(len(column)):
        for j in range(i + 1, len(column)):
            a = column[i]
            b = column[j]

            if a == "-" and b == "-":
                continue
            if a == "-" or b == "-":
                score += params.gap_open
            elif a == b:
                score += params.match
            else:
                score += params.mismatch

    return max(score + 10.0, 0.1)


# Tutaj mrowka wybiera ruch na podstawie feromonu i heurystyki
def choose_move(rng, sequences, positions, lengths, pheromone, params):
    moves = possible_moves(positions, lengths)
    weights = []

    for move in moves:
        column = move_to_column(sequences, positions, move)
        tau = pheromone.get(move, 1.0)
        eta = column_heuristic(column, params)
        # Klasyczna idea ACO feromon^alpha * heurystyka^beta
        weights.append((tau ** params.alpha) * (eta ** params.beta))

    total = sum(weights)
    pick = rng.uniform(0, total)
    current = 0.0

    for move, weight in zip(moves, weights):
        current += weight
        if pick <= current:
            return move

    return moves[-1]


# Ta funkcja budowala cale dopasowanie jednej mrowki od poczatku do konca
def build_ant_alignment(rng, sequences, pheromone, params):
    positions = [0] * len(sequences)
    lengths = [len(seq) for seq in sequences]
    alignment = [""] * len(sequences)
    used_moves = []

    while any(positions[i] < lengths[i] for i in range(len(sequences))):
        move = choose_move(rng, sequences, positions, lengths, pheromone, params)
        used_moves.append(move)

        for i in range(len(sequences)):
            if i in move:
                alignment[i] += sequences[i][positions[i]]
                positions[i] += 1
            else:
                alignment[i] += "-"

    return remove_empty_columns(alignment), used_moves


# Tutaj dopisalem parowanie feromonu czyli stare informacje stopniowo slably
def evaporate_pheromone(pheromone, params):
    # Parowanie oslabialo stare decyzje zeby algorytm nie utknal za szybko
    for move in list(pheromone.keys()):
        pheromone[move] *= (1.0 - params.evaporation)
        if pheromone[move] < 0.000001:
            del pheromone[move]


# Tutaj dopisalem dodawanie feromonu do ruchow ktore wystapily w dobrym rozwiazaniu
def add_pheromone(pheromone, moves, score, params):
    # Wzmacniane sa ruchy ktore wystapily w najlepszym rozwiazaniu danej iteracji
    amount = params.deposit * max(1.0, score + 100.0)
    for move in moves:
        pheromone[move] = pheromone.get(move, 1.0) + amount


# Glowna petla ACO iteracje mrowki wybor najlepszego wyniku i aktualizacja feromonu
def run_aco(sequences, params):
    validate_sequences(sequences)
    validate_params(params)

    rng = random.Random(params.seed)
    pheromone = {}
    best_alignment = None
    best_score = -10**9
    best_scores_by_iteration = []

    for _ in range(params.iterations):
        iteration_best_moves = None
        iteration_best_score = -10**9

        for _ in range(params.ants):
            alignment, moves = build_ant_alignment(rng, sequences, pheromone, params)
            validate_alignment(sequences, alignment)
            score = score_alignment(alignment, params)

            if score > iteration_best_score:
                iteration_best_moves = moves
                iteration_best_score = score

            if score > best_score:
                best_alignment = alignment
                best_score = score

        evaporate_pheromone(pheromone, params)
        add_pheromone(pheromone, iteration_best_moves, iteration_best_score, params)
        best_scores_by_iteration.append(best_score)

    return best_alignment, best_score, best_scores_by_iteration


# Funkcja zbiorcza robi wynik startowy odpala ACO i zwraca wszystko co potem zapisujemy
def solve_msa(sequences, params):
    validate_sequences(sequences)
    validate_params(params)

    start_time = time.time()

    start_alignment = random_start_alignment(sequences, params.seed + 1000)
    validate_alignment(sequences, start_alignment)
    start_score = score_alignment(start_alignment, params)

    best_alignment, best_score, history = run_aco(sequences, params)
    elapsed = time.time() - start_time

    return {
        "sequences": sequences,
        "start_alignment": start_alignment,
        "start_score": start_score,
        "best_alignment": best_alignment,
        "best_score": best_score,
        "improvement": best_score - start_score,
        "history": history,
        "elapsed": elapsed,
        "params": params,
    }
