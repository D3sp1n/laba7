import csv
import os
from datetime import datetime, date

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment


DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "employees.csv")
XLSX_FILE = os.path.join(DATA_DIR, "employees.xlsx")


def calculate_age(birth_date: date) -> int:
    today = date.today()
    age = today.year - birth_date.year

    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


def get_age_category(age: int) -> str:
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 46 <= age <= 70:
        return "45-70"
    else:
        return "older_70"


def format_sheet(sheet):
    for cell in sheet[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in sheet.iter_rows():
        for cell in row:
            cell.alignment = Alignment(vertical="center", wrap_text=True)

    widths = {
        "A": 6,
        "B": 18,
        "C": 16,
        "D": 20,
        "E": 18,
        "F": 18,
        "G": 20,
        "H": 22,
        "I": 35,
        "J": 20,
        "K": 30,
    }

    for col, width in widths.items():
        sheet.column_dimensions[col].width = width


def read_csv_file():
    if not os.path.exists(CSV_FILE):
        print("Помилка: файл CSV відсутній.")
        return None

    try:
        with open(CSV_FILE, mode="r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        if len(rows) == 0:
            print("Помилка: CSV файл порожній або не містить даних.")
            return None

        return rows

    except Exception as error:
        print("Помилка: відсутній CSV файл або виникла проблема при його відкритті.")
        print("Деталі:", error)
        return None


def main():
    rows = read_csv_file()

    if rows is None:
        return

    print("Кількість рядків CSV:", len(rows))

    try:
        workbook = Workbook()

        sheet_all = workbook.active
        sheet_all.title = "all"

        sheet_younger_18 = workbook.create_sheet("younger_18")
        sheet_18_45 = workbook.create_sheet("18-45")
        sheet_45_70 = workbook.create_sheet("45-70")
        sheet_older_70 = workbook.create_sheet("older_70")

        headers_all = [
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
            "Email",
        ]

        headers_category = [
            "№",
            "Прізвище",
            "Ім'я",
            "По батькові",
            "Дата народження",
            "Вік",
        ]

        sheet_all.append(headers_all)
        sheet_younger_18.append(headers_category)
        sheet_18_45.append(headers_category)
        sheet_45_70.append(headers_category)
        sheet_older_70.append(headers_category)

        for row in rows:
            sheet_all.append([
                row.get("№", ""),
                row.get("Прізвище", ""),
                row.get("Ім'я", ""),
                row.get("По батькові", ""),
                row.get("Стать", ""),
                row.get("Дата народження", ""),
                row.get("Посада", ""),
                row.get("Місто проживання", ""),
                row.get("Адреса проживання", ""),
                row.get("Телефон", ""),
                row.get("Email", ""),
            ])

            birth_date = datetime.strptime(row["Дата народження"], "%d.%m.%Y").date()
            age = calculate_age(birth_date)
            category = get_age_category(age)

            category_row = [
                row.get("№", ""),
                row.get("Прізвище", ""),
                row.get("Ім'я", ""),
                row.get("По батькові", ""),
                row.get("Дата народження", ""),
                age,
            ]

            if category == "younger_18":
                sheet_younger_18.append(category_row)
            elif category == "18-45":
                sheet_18_45.append(category_row)
            elif category == "45-70":
                sheet_45_70.append(category_row)
            else:
                sheet_older_70.append(category_row)

        for sheet in [
            sheet_all,
            sheet_younger_18,
            sheet_18_45,
            sheet_45_70,
            sheet_older_70,
        ]:
            format_sheet(sheet)

        workbook.save(XLSX_FILE)

        print("Рядків all:", sheet_all.max_row)
        print("Рядків younger_18:", sheet_younger_18.max_row)
        print("Рядків 18-45:", sheet_18_45.max_row)
        print("Рядків 45-70:", sheet_45_70.max_row)
        print("Рядків older_70:", sheet_older_70.max_row)
        print("Ok")

    except Exception as error:
        print("Помилка: неможливо створити XLSX файл.")
        print("Деталі:", error)


if __name__ == "__main__":
    main()