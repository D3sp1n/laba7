import csv
import os
import random
from datetime import date, datetime
from faker import Faker

fake = Faker(locale='uk_UA')

DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "employees.csv")
RECORDS_COUNT = 500

MALE_PATRONYMICS = [
    "Іванович", "Петрович", "Миколайович", "Олександрович", "Володимирович",
    "Сергійович", "Андрійович", "Васильович", "Юрійович", "Олегович",
    "Дмитрович", "Романович", "Павлович", "Григорович", "Богданович",
    "Артемович", "Віталійович", "Максимович", "Степанович", "Євгенович"
]

FEMALE_PATRONYMICS = [
    "Іванівна", "Петрівна", "Миколаївна", "Олександрівна", "Володимирівна",
    "Сергіївна", "Андріївна", "Василівна", "Юріївна", "Олегівна",
    "Дмитрівна", "Романівна", "Павлівна", "Григорівна", "Богданівна",
    "Артемівна", "Віталіївна", "Максимівна", "Степанівна", "Євгенівна"
]

POSITIONS = [
    "Менеджер", "Бухгалтер", "Інженер", "Програміст", "Аналітик",
    "Оператор", "Адміністратор", "Маркетолог", "Дизайнер", "Логіст",
    "Касир", "Фахівець з кадрів", "Секретар", "Юрист", "Економіст"
]

CITIES = [
    "Київ", "Львів", "Харків", "Одеса", "Дніпро",
    "Запоріжжя", "Вінниця", "Полтава", "Черкаси", "Тернопіль",
    "Івано-Франківськ", "Рівне", "Житомир", "Чернівці", "Ужгород"
]


def calculate_age(birth_date: date) -> int:
    today = date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def random_birth_date() -> date:
    start_date = date(1946, 1, 1)
    end_date = date(2011, 12, 31)
    days_between = (end_date - start_date).days
    random_days = random.randint(0, days_between)
    return start_date.fromordinal(start_date.toordinal() + random_days)


def generate_employee(index: int, gender: str) -> list:
    if gender == "Чоловіча":
        last_name = fake.last_name_male()
        first_name = fake.first_name_male()
        patronymic = random.choice(MALE_PATRONYMICS)
    else:
        last_name = fake.last_name_female()
        first_name = fake.first_name_female()
        patronymic = random.choice(FEMALE_PATRONYMICS)

    birth_date = random_birth_date()
    city = random.choice(CITIES)
    address = fake.street_address()
    phone = fake.phone_number()
    email = fake.email()
    position = random.choice(POSITIONS)

    return [
        index,
        last_name,
        first_name,
        patronymic,
        gender,
        birth_date.strftime("%d.%m.%Y"),
        position,
        city,
        address,
        phone,
        email
    ]


def main():
    os.makedirs(DATA_DIR, exist_ok=True)

    headers = [
        "№",
        "Прізвище",
        "Ім'я",
        "По батькові",
        "Стать",
        "Дата народження",
        "Посада",
        "Місто проживання",
        "Адреса проживання",
        "Телефон",
        "Email"
    ]

    male_count = int(RECORDS_COUNT * 0.6)
    female_count = RECORDS_COUNT - male_count

    genders = ["Чоловіча"] * male_count + ["Жіноча"] * female_count
    random.shuffle(genders)

    with open(CSV_FILE, mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for i in range(1, RECORDS_COUNT + 1):
            employee = generate_employee(i, genders[i - 1])
            writer.writerow(employee)

    print("Ok")


if __name__ == "__main__":
    main()