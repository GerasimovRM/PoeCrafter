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


def choose_num_mods(pool_size):
    if pool_size not in POOL_PROBABILITIES:
        return 0
    counts, weights = POOL_PROBABILITIES[pool_size]
    return random.choices(counts, weights=weights)[0]


def recombine(mods1, mods2):
    pool = list(HYPOTHESIS(mods1 + mods2))
    num_mods = choose_num_mods(len(pool))
    return tuple(sorted(random.sample(pool, num_mods))) if num_mods else tuple()


def run_simulation(item1, item2, trials=300_000):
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

    print("\nВозможные комбинации модов:")
    for outcome, count in sorted_outcomes:
        outcome_str = ''.join(outcome) if outcome else "(пусто)"
        print(f"{outcome_str}: {count / trials:.2%}")

    print("\nШансы по количеству модов:")
    for num_mods in sorted(mods_distribution.keys()):
        print(f"{num_mods} модов: {mods_distribution[num_mods] / trials:.2%}")
