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


def choose_num_mods(pool_size):
    if pool_size not in POOL_PROBABILITIES:
        return 0
    counts, weights = POOL_PROBABILITIES[pool_size]
    return random.choices(counts, weights=weights)[0]


def recombine_mods(mods1, mods2):
    pool = list(set(mods1 + mods2))
    num_mods = choose_num_mods(len(pool))
    return random.sample(pool, num_mods) if num_mods else []


def recombine(item1, item2):
    return {
        'prefixes': sorted(recombine_mods(item1['prefixes'], item2['prefixes'])),
        'suffixes': sorted(recombine_mods(item1['suffixes'], item2['suffixes']))
    }


def run_attempt(base, added, trials=1000):
    best = {'prefixes': [], 'suffixes': []}
    for _ in range(trials):
        result = recombine(base, added)
        if len(result['prefixes']) + len(result['suffixes']) > len(best['prefixes']) + len(best['suffixes']):
            best = result
    return best


def format_item(item):
    p = ', '.join(item['prefixes']) or '-'
    s = ', '.join(item['suffixes']) or '-'
    return f"P:[{p}] S:[{s}]"


def optimize(target_prefixes, target_suffixes, all_prefixes, all_suffixes, trials_per_step=2000):
    used_mods = set()
    current = {'prefixes': [], 'suffixes': []}

    print(f"\nЦель: {target_prefixes} префикса, {target_suffixes} суффикса")

    while len(current['prefixes']) < target_prefixes or len(current['suffixes']) < target_suffixes:
        needed_prefix = len(current['prefixes']) < target_prefixes
        needed_suffix = len(current['suffixes']) < target_suffixes

        candidates = []
        for mod in all_prefixes:
            if mod not in used_mods and needed_prefix:
                candidates.append(('prefixes', mod))
        for mod in all_suffixes:
            if mod not in used_mods and needed_suffix:
                candidates.append(('suffixes', mod))

        if not candidates:
            print("Больше нечего добавлять.")
            break

        best_result = None
        best_gain = -1
        best_choice = None

        for side, mod in candidates:
            added = {'prefixes': [], 'suffixes': []}
            added[side] = [mod]
            result = run_attempt(current, added, trials=trials_per_step)
            gain = (
                min(len(result['prefixes']), target_prefixes) +
                min(len(result['suffixes']), target_suffixes)
            )
            if gain > best_gain:
                best_gain = gain
                best_result = result
                best_choice = (side, mod)

        if not best_result:
            print("Не удалось улучшить предмет.")
            break

        side, mod = best_choice
        used_mods.add(mod)
        current = best_result

        print(f"Добавляем {mod} в {side}, теперь {format_item(current)}")

    print(f"\nИтоговый предмет: {format_item(current)}")
    return current


# Префиксы и суффиксы как моды
ALL_PREFIXES = ['P1', 'P2', 'P3']
ALL_SUFFIXES = ['S1', 'S2', 'S3']

# Тестовые случаи
optimize(2, 2, ALL_PREFIXES, ALL_SUFFIXES)
optimize(3, 2, ALL_PREFIXES, ALL_SUFFIXES)
optimize(2, 3, ALL_PREFIXES, ALL_SUFFIXES)
optimize(3, 1, ALL_PREFIXES, ALL_SUFFIXES)
optimize(1, 3, ALL_PREFIXES, ALL_SUFFIXES)
optimize(3, 0, ALL_PREFIXES, ALL_SUFFIXES)
optimize(0, 3, ALL_PREFIXES, ALL_SUFFIXES)
