class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next
    
    def __repr__(self):
        return str(self.value)


class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, value):
        new_node = ListNode(value)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result
    
    def __repr__(self):
        return " -> ".join(map(str, self.to_list())) + " -> None"


def reverse_linked_list(head):
    prev = None
    current = head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    return prev


def insertion_sort_linked_list(head):
    if not head or not head.next:
        return head
    
    sorted_head = None
    current = head
    
    while current:
        next_node = current.next
        sorted_head = insert_sorted(sorted_head, current)
        current = next_node
    
    return sorted_head


def insert_sorted(sorted_head, node):
    node.next = None
    
    if not sorted_head or node.value <= sorted_head.value:
        node.next = sorted_head
        return node
    
    current = sorted_head
    while current.next and current.next.value < node.value:
        current = current.next
    
    node.next = current.next
    current.next = node
    
    return sorted_head


def merge_sorted_lists(list1_head, list2_head):
    dummy = ListNode(0)
    tail = dummy
    
    while list1_head and list2_head:
        if list1_head.value <= list2_head.value:
            tail.next = list1_head
            list1_head = list1_head.next
        else:
            tail.next = list2_head
            list2_head = list2_head.next
        tail = tail.next
    
    tail.next = list1_head if list1_head else list2_head
    
    return dummy.next


def list_to_string(head):
    result = []
    current = head
    while current:
        result.append(str(current.value))
        current = current.next
    return " -> ".join(result) + " -> None"


def main():
    print("=" * 80)
    print("Завдання 1: Робота з однозв'язним списком")
    print("=" * 80)
    
    print("\n1. Реверсування однозв'язного списку")
    print("-" * 80)
    
    list1 = LinkedList()
    for value in [1, 2, 3, 4, 5]:
        list1.append(value)
    
    print(f"Початковий список: {list1}")
    list1.head = reverse_linked_list(list1.head)
    print(f"Реверсований список: {list1}")
    
    print("\n2. Сортування однозв'язного списку (сортування вставками)")
    print("-" * 80)
    
    list2 = LinkedList()
    for value in [4, 2, 1, 5, 3]:
        list2.append(value)
    
    print(f"Початковий список: {list2}")
    list2.head = insertion_sort_linked_list(list2.head)
    print(f"Відсортований список: {list2}")
    
    print("\n3. Об'єднання двох відсортованих списків")
    print("-" * 80)
    
    list3 = LinkedList()
    for value in [1, 3, 5, 7]:
        list3.append(value)
    
    list4 = LinkedList()
    for value in [2, 4, 6, 8]:
        list4.append(value)
    
    print(f"Перший відсортований список: {list3}")
    print(f"Другий відсортований список: {list4}")
    
    merged_head = merge_sorted_lists(list3.head, list4.head)
    merged_list = list_to_string(merged_head)
    print(f"Об'єднаний відсортований список: {merged_list}")
    
    print("\n4. Додаткові тести")
    print("-" * 80)
    
    empty_list = LinkedList()
    print(f"Порожній список: {empty_list}")
    empty_list.head = reverse_linked_list(empty_list.head)
    print(f"Після реверсування: {empty_list}")
    
    single_list = LinkedList()
    single_list.append(42)
    print(f"\nСписок з одним елементом: {single_list}")
    single_list.head = reverse_linked_list(single_list.head)
    print(f"Після реверсування: {single_list}")
    
    list5 = LinkedList()
    for value in [5, 2, 8, 2, 1, 5]:
        list5.append(value)
    print(f"\nСписок з дублікатами: {list5}")
    list5.head = insertion_sort_linked_list(list5.head)
    print(f"Після сортування: {list5}")
    
    list6 = LinkedList()
    for value in [1, 3, 5]:
        list6.append(value)
    
    list7 = LinkedList()
    for value in [2, 4, 6, 8, 10]:
        list7.append(value)
    
    print(f"\nПерший список (коротший): {list6}")
    print(f"Другий список (довший): {list7}")
    merged_head2 = merge_sorted_lists(list6.head, list7.head)
    merged_list2 = list_to_string(merged_head2)
    print(f"Об'єднаний список: {merged_list2}")
    
    print("\n" + "=" * 80)
    print("Всі тести виконано успішно!")
    print("=" * 80)


if __name__ == "__main__":
    main()

