def greedy_algorithm(items, budget):
    items_with_ratio = []
    for name, info in items.items():
        ratio = info['calories'] / info['cost']
        items_with_ratio.append((name, info['cost'], info['calories'], ratio))
    
    items_with_ratio.sort(key=lambda x: x[3], reverse=True)
    
    selected_items = []
    total_calories = 0
    used_budget = 0
    
    for name, cost, calories, ratio in items_with_ratio:
        if used_budget + cost <= budget:
            selected_items.append(name)
            total_calories += calories
            used_budget += cost
    
    return selected_items, total_calories, used_budget


def dynamic_programming(items, budget):
    items_list = [(name, info['cost'], info['calories']) 
                  for name, info in items.items()]
    n = len(items_list)
    
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        name, cost, calories = items_list[i - 1]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            
            if w >= cost:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)
    
    selected_items = []
    w = budget
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, cost, calories = items_list[i - 1]
            selected_items.append(name)
            w -= cost
    
    selected_items.reverse()
    total_calories = dp[n][budget]
    used_budget = budget - w
    
    return selected_items, total_calories, used_budget


def print_results(items, selected_items, total_calories, used_budget, algorithm_name):
    print(f"\n{algorithm_name}:")
    print("-" * 80)
    
    if not selected_items:
        print("  Жодна страва не вибрана.")
        return
    
    print(f"  Вибрані страви: {', '.join(selected_items)}")
    print(f"\n  Деталі вибраних страв:")
    
    total_cost = 0
    for item_name in selected_items:
        cost = items[item_name]['cost']
        calories = items[item_name]['calories']
        ratio = calories / cost
        total_cost += cost
        print(f"    {item_name:15s} - Вартість: {cost:3d}, Калорії: {calories:4d}, "
              f"Співвідношення: {ratio:.2f}")
    
    print(f"\n  Загальна калорійність: {total_calories}")
    print(f"  Використаний бюджет: {used_budget} / {used_budget}")
    print(f"  Залишок бюджету: {used_budget - total_cost}")


def compare_algorithms(items, budget):
    print("\n" + "=" * 80)
    print("Порівняння алгоритмів")
    print("=" * 80)
    
    greedy_items, greedy_calories, greedy_budget = greedy_algorithm(items, budget)
    print_results(items, greedy_items, greedy_calories, greedy_budget, 
                  "Жадібний алгоритм")
    
    dp_items, dp_calories, dp_budget = dynamic_programming(items, budget)
    print_results(items, dp_items, dp_calories, dp_budget, 
                  "Динамічне програмування")
    
    print("\n" + "-" * 80)
    print("Порівняння результатів:")
    print("-" * 80)
    print(f"  Жадібний алгоритм:        {greedy_calories} калорій")
    print(f"  Динамічне програмування:  {dp_calories} калорій")
    print(f"  Різниця:                  {dp_calories - greedy_calories} калорій")
    
    if dp_calories > greedy_calories:
        print(f"\n  ✅ Динамічне програмування знайшло краще рішення!")
    elif dp_calories == greedy_calories:
        print(f"\n  ⚖️  Обидва алгоритми дали однаковий результат!")
    else:
        print(f"\n  ⚠️  Жадібний алгоритм дав кращий результат (рідкісний випадок)")


def main():
    print("=" * 80)
    print("Завдання 6: Жадібні алгоритми та динамічне програмування")
    print("=" * 80)
    
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    
    print("\nДоступні страви:")
    print("-" * 80)
    for name, info in items.items():
        ratio = info['calories'] / info['cost']
        print(f"  {name:15s} - Вартість: {info['cost']:3d}, "
              f"Калорії: {info['calories']:4d}, "
              f"Співвідношення: {ratio:.2f}")
    
    print("\n" + "-" * 80)
    try:
        budget_input = input("Введіть бюджет (за замовчуванням 100): ").strip()
        budget = int(budget_input) if budget_input.isdigit() else 100
    except:
        budget = 100
    
    print(f"\nБюджет: {budget}")
    
    compare_algorithms(items, budget)
    
    print("\n" + "=" * 80)
    print("Додаткові тести з різними бюджетами")
    print("=" * 80)
    
    test_budgets = [50, 75, 100, 125, 150]
    
    for test_budget in test_budgets:
        print(f"\nБюджет: {test_budget}")
        print("-" * 40)
        
        greedy_items, greedy_calories, _ = greedy_algorithm(items, test_budget)
        dp_items, dp_calories, _ = dynamic_programming(items, test_budget)
        
        print(f"Жадібний:        {greedy_calories:4d} калорій - {', '.join(greedy_items)}")
        print(f"Динамічне прогр.: {dp_calories:4d} калорій - {', '.join(dp_items)}")
    
    print("\n" + "=" * 80)
    print("Аналіз завершено!")
    print("=" * 80)


if __name__ == "__main__":
    main()
