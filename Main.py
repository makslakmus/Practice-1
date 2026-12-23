from datetime import date
import calendar


def get_weekday(day, month, year):
    weekdays = [
        "Понедельник",
        "Вторник",
        "Среда",
        "Четверг",
        "Пятница",
        "Суббота",
        "Воскресенье"
    ]

    birthday = date(year, month, day)
    return weekdays[birthday.weekday()]


def is_leap_year(year):
    return calendar.isleap(year)


def calculate_age(day, month, year):
    today = date.today()
    age = today.year - year

    if (today.month, today.day) < (month, day):
        age -= 1

    return age


digits = {
    "0": ["***", "* *", "* *", "* *", "***"],
    "1": [" * ", "** ", " * ", " * ", "***"],
    "2": ["***", "  *", "***", "*  ", "***"],
    "3": ["***", "  *", "***", "  *", "***"],
    "4": ["* *", "* *", "***", "  *", "  *"],
    "5": ["***", "*  ", "***", "  *", "***"],
    "6": ["***", "*  ", "***", "* *", "***"],
    "7": ["***", "  *", "  *", "  *", "  *"],
    "8": ["***", "* *", "***", "* *", "***"],
    "9": ["***", "* *", "***", "  *", "***"],
    ".": ["   ", "   ", "   ", "   ", " * "]
}


def display_date(day, month, year):
    date_string = f"{day:02}.{month:02}.{year}"

    for i in range(5):
        for char in date_string:
            print(digits[char][i], end=" ")
        print()


def main():
    try:
        day = int(input("Введите день рождения: "))
        month = int(input("Введите месяц рождения: "))
        year = int(input("Введите год рождения: "))

        birthday = date(year, month, day)

        if birthday > date.today():
            print("Ошибка! Дата рождения в будущем.")
            return

        print("\nДень недели:",
              get_weekday(day, month, year))

        if is_leap_year(year):
            print("Год високосный.")
        else:
            print("Год не високосный.")

        print("Возраст:",
              calculate_age(day, month, year))

        print("\nДата рождения звёздочками:\n")
        display_date(day, month, year)

    except ValueError:
        print("Ошибка! Введена некорректная дата.")


if __name__ == "__main__":
    main()
