from datetime import date

WEEKDAYS = (
    "понедельник",
    "вторник",
    "среда",
    "четверг",
    "пятница",
    "суббота",
    "воскресенье",
)

DIGITS = {
    "0": (" ***** ", "*     *", "*     *", "*     *", "*     *", "*     *", " ***** "),
    "1": ("   *   ", "  **   ", " * *   ", "   *   ", "   *   ", "   *   ", " ***** "),
    "2": (" ***** ", "*     *", "      *", "     * ", "   *   ", " *     ", "*******"),
    "3": (" ***** ", "      *", "      *", " ***** ", "      *", "      *", " ***** "),
    "4": ("*     *", "*     *", "*     *", "*******", "      *", "      *", "      *"),
    "5": ("*******", "*      ", "*      ", "****** ", "      *", "*     *", " ***** "),
    "6": (" ***** ", "*      ", "*      ", "****** ", "*     *", "*     *", " ***** "),
    "7": ("*******", "      *", "     * ", "    *  ", "   *   ", "  *    ", " *     "),
    "8": (" ***** ", "*     *", "*     *", " ***** ", "*     *", "*     *", " ***** "),
    "9": (" ***** ", "*     *", "*     *", " ******", "      *", "      *", " ***** "),
}


def get_weekday(birth_date):
    """Возвращает русское название дня недели для указанной даты."""
    return WEEKDAYS[birth_date.weekday()]


def is_leap_year(year):
    """Проверяет год по правилам григорианского календаря."""
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def calculate_age(birth_date, today=None):
    """Вычисляет полный возраст с учетом того, наступил ли день рождения."""
    today = today or date.today()
    if birth_date > today:
        raise ValueError("Дата рождения не может находиться в будущем.")

    age = today.year - birth_date.year
    birthday_not_reached = (today.month, today.day) < (birth_date.month, birth_date.day)
    if birthday_not_reached:
        age -= 1
    return age


def render_date(birth_date):
    """Формирует семь строк с датой, нарисованной звездочками."""
    date_text = birth_date.strftime("%d %m %Y")
    rows = [""] * 7

    for char in date_text:
        if char == " ":
            for row_index in range(7):
                rows[row_index] += "   "
            continue

        digit = DIGITS[char]
        for row_index in range(7):
            rows[row_index] += digit[row_index] + " "

    return "\n".join(rows)


def read_number(prompt, minimum, maximum):
    """Запрашивает целое число до получения значения из допустимого диапазона."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print("Нужно ввести целое число.")
            continue

        if minimum <= value <= maximum:
            return value
        print(f"Допустимые значения: от {minimum} до {maximum}.")


def main():
    print("Введите дату своего рождения.")
    day = read_number("День: ", 1, 31)
    month = read_number("Месяц: ", 1, 12)
    year = read_number("Год: ", 1, date.today().year)

    try:
        birth_date = date(year, month, day)
        age = calculate_age(birth_date)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return

    print(f"\nДень недели: {get_weekday(birth_date)}")
    print("Год високосный." if is_leap_year(year) else "Год не является високосным.")
    print(f"Полных лет: {age}\n")
    print(render_date(birth_date))


if __name__ == "__main__":
    main()
