import random
from collections import Counter

POOL_PROBABILITIES = {
    1: ([0, 1], [0.333, 0.666]),
    2: ([1, 2], [0.666, 0.333]),
    3: ([1, 2, 3], [0.3, 0.5, 0.2]),
    4: ([1, 2, 3], [0.1, 0.55, 0.35]),
    5: ([2, 3], [0.5, 0.5]),
    6: ([2, 3], [0.3, 0.7]),
}

HYPOTHESIS = set
NEG_HYPOTHESIS = set if HYPOTHESIS is list else list

def choose_num_mods(pool):
    # Учитываем повторы
    unique_mods = HYPOTHESIS(pool)

    # Особое правило: если мод один, но встречается >=2 раза, шанс = 100% на 1 мод
    if len(unique_mods) == 1 and pool.count(list(unique_mods)[0]) > 1:
        return 1

    size = len(unique_mods)
    if size not in POOL_PROBABILITIES:
        return 0

    counts, weights = POOL_PROBABILITIES[size]
    return random.choices(counts, weights=weights)[0]


def recombine(mods1, mods2):
    pool = list(mods1 + mods2)
    num_mods = choose_num_mods(pool)

    if num_mods == 0:
        return tuple()

    unique_pool = sorted(HYPOTHESIS(pool))

    num_mods = min(num_mods, len(unique_pool))

    return tuple(sorted(NEG_HYPOTHESIS(random.sample(unique_pool, num_mods))))


def run_simulation(item1, item2, trials=600000):
    outcomes = Counter()
    mods_distribution = Counter()

    for _ in range(trials):
        result = recombine(item1, item2)
        outcomes[result] += 1
        mods_distribution[len(result)] += 1

    sorted_outcomes = sorted(
        outcomes.items(),
        key=lambda x: (len(x[0]), ''.join(x[0]))
    )

    print(f"\nПроверка: {item1} + {item2}")
    print("\nВозможные комбинации модов:")
    for outcome, count in sorted_outcomes:
        outcome_str = ''.join(outcome) if outcome else "(пусто)"
        print(f"{outcome_str}: {count / trials:.2%}")

    print("\nШансы по количеству модов:")
    for num_mods in sorted(mods_distribution.keys()):
        print(f"{num_mods} модов: {mods_distribution[num_mods] / trials:.2%}")