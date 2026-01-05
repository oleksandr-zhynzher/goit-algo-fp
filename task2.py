import matplotlib.pyplot as plt
import math


def draw_pythagorean_tree(ax, x1, y1, x2, y2, depth, max_depth, angle=45):
    if depth > max_depth:
        return
    
    ax.plot([x1, x2], [y1, y2], 'b-', linewidth=2)
    
    dx = x2 - x1
    dy = y2 - y1
    length = math.sqrt(dx**2 + dy**2)
    current_angle = math.atan2(dy, dx)
    
    angle_rad = math.radians(angle)
    
    x3 = x2 - dy * (length / math.sqrt(dx**2 + dy**2))
    y3 = y2 + dx * (length / math.sqrt(dx**2 + dy**2))
    x4 = x1 - dy * (length / math.sqrt(dx**2 + dy**2))
    y4 = y1 + dx * (length / math.sqrt(dx**2 + dy**2))
    
    center_x = (x2 + x3) / 2
    center_y = (y2 + y3) / 2
    
    new_length = length * math.cos(angle_rad)
    
    left_angle = current_angle + angle_rad
    left_x = center_x + new_length * math.cos(left_angle)
    left_y = center_y + new_length * math.sin(left_angle)
    
    right_angle = current_angle - angle_rad
    right_x = center_x + new_length * math.cos(right_angle)
    right_y = center_y + new_length * math.sin(right_angle)
    
    draw_pythagorean_tree(ax, x2, y2, left_x, left_y, depth + 1, max_depth, angle)
    draw_pythagorean_tree(ax, x2, y2, right_x, right_y, depth + 1, max_depth, angle)


def create_pythagorean_tree(max_depth=5, initial_length=100, angle=45):
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Дерево Піфагора (рівень рекурсії: {max_depth})', 
                 fontsize=16, fontweight='bold', pad=20)
    
    x1, y1 = 0, 0
    x2, y2 = 0, initial_length
    
    draw_pythagorean_tree(ax, x1, y1, x2, y2, 0, max_depth, angle)
    
    margin = initial_length * 0.3
    ax.set_xlim(-initial_length - margin, initial_length + margin)
    ax.set_ylim(-margin, initial_length * 1.5 + margin)
    
    plt.tight_layout()
    plt.savefig(f'pythagorean_tree_depth_{max_depth}.png', dpi=300, bbox_inches='tight')
    print(f"Фрактал збережено у файл 'pythagorean_tree_depth_{max_depth}.png'")
    plt.show()


def main():
    print("=" * 80)
    print("Завдання 2: Створення фрактала 'дерево Піфагора'")
    print("=" * 80)
    
    try:
        depth = input("\nВведіть рівень рекурсії (за замовчуванням 5): ").strip()
        depth = int(depth) if depth.isdigit() else 5
        
        if depth < 0:
            print("Рівень рекурсії не може бути від'ємним. Використовується значення за замовчуванням: 5")
            depth = 5
        elif depth > 10:
            print("⚠️  Увага: великий рівень рекурсії може призвести до довгого часу виконання.")
            confirm = input("Продовжити? (y/n): ").strip().lower()
            if confirm != 'y':
                depth = 5
                print("Використовується значення за замовчуванням: 5")
        
        print(f"\nГенерація дерева Піфагора з рівнем рекурсії {depth}...")
        create_pythagorean_tree(max_depth=depth)
        
        print("\n✅ Фрактал успішно створено!")
        
        print("\n" + "-" * 80)
        print("Створення додаткових прикладів з різними рівнями рекурсії...")
        
        for demo_depth in [3, 4, 6]:
            if demo_depth != depth:
                print(f"Створення дерева з рівнем {demo_depth}...")
                create_pythagorean_tree(max_depth=demo_depth)
        
    except KeyboardInterrupt:
        print("\n\nПрограму перервано користувачем.")
    except Exception as e:
        print(f"\n❌ Помилка: {e}")


if __name__ == "__main__":
    main()
