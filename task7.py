import random
import matplotlib.pyplot as plt
from collections import Counter


def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    return total, die1, die2


def monte_carlo_simulation(num_rolls=10000):
    results = []
    
    for _ in range(num_rolls):
        total, _, _ = roll_dice()
        results.append(total)
    
    counts = Counter(results)
    
    probabilities = {sum_value: count / num_rolls 
                     for sum_value, count in counts.items()}
    
    return counts, probabilities


def analytical_probabilities():
    total_combinations = 36
    
    analytical = {}
    for sum_value in range(2, 13):
        count = 0
        for die1 in range(1, 7):
            for die2 in range(1, 7):
                if die1 + die2 == sum_value:
                    count += 1
        analytical[sum_value] = count / total_combinations
    
    return analytical


def create_probability_table(monte_carlo_probs, analytical_probs):
    print("\n" + "=" * 80)
    print("Таблиця ймовірностей сум при киданні двох кубиків")
    print("=" * 80)
    
    print(f"\n{'Сума':<8} {'Аналітична ймовірність':<25} {'Монте-Карло':<20} {'Різниця':<15}")
    print("-" * 80)
    
    combinations = {2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 8: 5, 9: 4, 10: 3, 11: 2, 12: 1}
    
    for sum_value in range(2, 13):
        anal_prob = analytical_probs.get(sum_value, 0)
        mc_prob = monte_carlo_probs.get(sum_value, 0)
        difference = abs(mc_prob - anal_prob)
        comb = combinations[sum_value]
        anal_percent = anal_prob * 100
        mc_percent = mc_prob * 100
        
        anal_str = f"{anal_percent:.2f}% ({comb}/36)"
        mc_str = f"{mc_percent:.2f}%"
        
        print(f"{sum_value:<8} {anal_str:<25} {mc_str:<20} {difference:<15.4f}")
    
    print("=" * 80)


def visualize_probabilities(monte_carlo_probs, analytical_probs, num_rolls):
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs.get(s, 0) for s in sums]
    anal_values = [analytical_probs.get(s, 0) for s in sums]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    x = range(len(sums))
    width = 0.35
    
    ax1.bar([i - width/2 for i in x], mc_values, width, 
            label='Монте-Карло', alpha=0.8, color='skyblue')
    ax1.bar([i + width/2 for i in x], anal_values, width, 
            label='Аналітична', alpha=0.8, color='coral')
    
    ax1.set_xlabel('Сума', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Ймовірність', fontsize=12, fontweight='bold')
    ax1.set_title(f'Порівняння ймовірностей (кількість кидків: {num_rolls:,})', 
                  fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(sums)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    ax2.plot(sums, mc_values, 'o-', label='Монте-Карло', 
             linewidth=2, markersize=8, color='skyblue')
    ax2.plot(sums, anal_values, 's-', label='Аналітична', 
             linewidth=2, markersize=8, color='coral')
    
    ax2.set_xlabel('Сума', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Ймовірність', fontsize=12, fontweight='bold')
    ax2.set_title('Ймовірності сум при киданні двох кубиків', 
                  fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('monte_carlo_dice_probabilities.png', dpi=300, bbox_inches='tight')
    print(f"\nГрафік збережено у файл 'monte_carlo_dice_probabilities.png'")
    plt.show()


def main():
    print("=" * 80)
    print("Завдання 7: Метод Монте-Карло для кидання двох кубиків")
    print("=" * 80)
    
    print("\nВведіть кількість кидків для симуляції.")
    print("(Рекомендовано: 10000 або більше для точних результатів)")
    
    try:
        num_rolls_input = input("Кількість кидків (за замовчуванням 10000): ").strip()
        num_rolls = int(num_rolls_input) if num_rolls_input.isdigit() else 10000
    except:
        num_rolls = 10000
    
    if num_rolls < 100:
        print("⚠️  Увага: мала кількість кидків може дати неточні результати.")
    
    print(f"\nВиконується симуляція {num_rolls:,} кидків...")
    
    counts, monte_carlo_probs = monte_carlo_simulation(num_rolls)
    
    analytical_probs = analytical_probabilities()
    
    print("\n" + "-" * 80)
    print("Результати симуляції:")
    print("-" * 80)
    print(f"{'Сума':<8} {'Кількість':<12} {'Ймовірність':<15} {'Відсоток':<12}")
    print("-" * 80)
    
    for sum_value in sorted(counts.keys()):
        count = counts[sum_value]
        prob = monte_carlo_probs[sum_value]
        percent = prob * 100
        print(f"{sum_value:<8} {count:<12} {prob:<15.4f} {percent:<12.2f}%")
    
    create_probability_table(monte_carlo_probs, analytical_probs)
    
    print("\nСтворення графіків...")
    visualize_probabilities(monte_carlo_probs, analytical_probs, num_rolls)
    
    print("\n" + "-" * 80)
    print("Аналіз точності методу Монте-Карло:")
    print("-" * 80)
    
    total_error = 0
    max_error = 0
    max_error_sum = None
    
    for sum_value in range(2, 13):
        mc_prob = monte_carlo_probs.get(sum_value, 0)
        anal_prob = analytical_probs.get(sum_value, 0)
        error = abs(mc_prob - anal_prob)
        total_error += error
        
        if error > max_error:
            max_error = error
            max_error_sum = sum_value
    
    avg_error = total_error / 11
    
    print(f"Середня абсолютна помилка: {avg_error:.6f}")
    print(f"Максимальна абсолютна помилка: {max_error:.6f} (для суми {max_error_sum})")
    print(f"\nТочність збільшується з кількістю кидків.")
    print(f"При {num_rolls:,} кидках помилка становить приблизно {avg_error*100:.2f}%")
    
    print("\n" + "-" * 80)
    print("Демонстрація збільшення точності з кількістю кидків:")
    print("-" * 80)
    
    test_sizes = [100, 1000, 10000, 100000]
    
    print(f"{'Кількість кидків':<20} {'Середня помилка':<20}")
    print("-" * 40)
    
    for test_size in test_sizes:
        _, test_probs = monte_carlo_simulation(test_size)
        test_error = sum(abs(test_probs.get(s, 0) - analytical_probs.get(s, 0)) 
                        for s in range(2, 13)) / 11
        print(f"{test_size:<20,} {test_error:<20.6f}")
    
    print("\n" + "=" * 80)
    print("Симуляція завершена успішно!")
    print("=" * 80)


if __name__ == "__main__":
    main()
