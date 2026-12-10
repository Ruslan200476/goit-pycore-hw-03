from datetime import datetime


def get_days_from_today(date_str):
    try:
        # Перетворюємо рядок у дату без часу
        given_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        # Отримуємо сьогоднішню дату без часу
        today = datetime.today().date()
        # Рахуємо різницю в днях
        delta = today - given_date
        return delta.days
    except ValueError:
        return None


# Перевірка
print(get_days_from_today("2020-10-09"))
print(get_days_from_today("2027-10-09"))
print(get_days_from_today("2020.10.09"))   