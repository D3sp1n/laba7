import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "employees.csv")


def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def get_age_category(age: int) -> str:
    if age < 18:
        return "younger_18"
    if 18 <= age <= 45:
        return "18-45"
    if 46 <= age <= 70:
        return "45-70"
    return "older_70"


def plot_bar(series, title, xlabel, ylabel):
    plt.figure(figsize=(8, 5))
    series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def main():
    try:
        if not os.path.exists(CSV_FILE):
            print("Помилка: файл CSV відсутній.")
            return

        df = pd.read_csv(CSV_FILE, encoding="utf-8-sig")
        print("Ok")

    except Exception:
        print("Помилка: відсутній CSV файл або виникла проблема при його відкритті.")
        return

    df["Дата народження"] = pd.to_datetime(df["Дата народження"], format="%d.%m.%Y")
    df["Вік"] = df["Дата народження"].apply(lambda x: calculate_age(x.date()))
    df["Вікова категорія"] = df["Вік"].apply(get_age_category)

    print("\nКількість співробітників за статтю:")
    gender_counts = df["Стать"].value_counts()
    print(gender_counts)

    plot_bar(
        gender_counts,
        "Кількість співробітників за статтю",
        "Стать",
        "Кількість"
    )

    print("\nКількість співробітників за віковими категоріями:")
    age_category_order = ["younger_18", "18-45", "45-70", "older_70"]
    age_counts = df["Вікова категорія"].value_counts().reindex(age_category_order, fill_value=0)
    print(age_counts)

    plot_bar(
        age_counts,
        "Кількість співробітників за віковими категоріями",
        "Вікова категорія",
        "Кількість"
    )

    print("\nКількість співробітників жіночої та чоловічої статі у кожній віковій категорії:")
    gender_age_counts = pd.crosstab(df["Вікова категорія"], df["Стать"]).reindex(age_category_order, fill_value=0)
    print(gender_age_counts)

    gender_age_counts.plot(kind="bar", figsize=(9, 5))
    plt.title("Стать у межах вікових категорій")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()

