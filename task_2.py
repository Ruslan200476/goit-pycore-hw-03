import random


def get_ticket_numbers(min_num, max_num, quantity):
    # Перевіряємо коректність вхідних параметрів
    if min_num < 1 or max_num > 1000 or min_num > max_num:
        return []
    if quantity < 1 or quantity > (max_num - min_num + 1):
        return []

    # Генеруємо унікальні номери білетів
    ticket_numbers = set()
    while len(ticket_numbers) < quantity:
        ticket_numbers.add(random.randint(min_num, max_num))

    return sorted(ticket_numbers)


# Приклад використання функції
lottery_numbers = get_ticket_numbers(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)
