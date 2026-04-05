from recombinator import run_simulation

if __name__ == "__main__":
    data = [
        ("1", "2A")
    ]

    for item1, item2 in data:
        print(f"\nПроверяем '{item1}' + '{item2}' (пул = {set(item1 + item2)})")
        run_simulation(item1, item2)
