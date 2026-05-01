import csv
import json
from connect import get_connection

def execute_sql_file(filename):
    conn = get_connection()
    cur = conn.cursor()

    with open(filename, "r", encoding="utf-8") as f:
        cur.execute(f.read())

    conn.commit()
    cur.close()
    conn.close()
    print(f"{filename} выполнен успешно")

def import_csv(filename):
    conn = get_connection()
    cur = conn.cursor()

    with open(filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()
            birthday = row["birthday"].strip()
            group_name = row["group"].strip()
            phone = row["phone"].strip()
            phone_type = row["type"].strip()

            cur.execute("""
                INSERT INTO contacts(name, email, birthday)
                VALUES (%s, %s, %s)
                ON CONFLICT (name) DO NOTHING
            """, (name, email, birthday))

            cur.execute("CALL add_phone(%s, %s, %s)", (name, phone, phone_type))
            cur.execute("CALL move_to_group(%s, %s)", (name, group_name))

    conn.commit()
    cur.close()
    conn.close()
    print("CSV импортирован успешно")

def add_contact(name, email, birthday):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO contacts(name, email, birthday)
        VALUES (%s, %s, %s)
        ON CONFLICT (name) DO NOTHING
    """, (name, email, birthday))

    conn.commit()
    cur.close()
    conn.close()
    print("Контакт добавлен")

def add_phone(name, phone, phone_type):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("CALL add_phone(%s, %s, %s)", (name, phone, phone_type))

    conn.commit()
    cur.close()
    conn.close()
    print("Телефон добавлен")

def search(query):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM search_contacts(%s)", (query,))
    rows = cur.fetchall()

    if len(rows) == 0:
        print("Ничего не найдено")
    else:
        for row in rows:
            print(row)

    cur.close()
    conn.close()

def export_json(filename):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.name, c.email, c.birthday, g.name, p.phone, p.type
        FROM contacts c
        LEFT JOIN groups g ON c.group_id = g.id
        LEFT JOIN phones p ON c.id = p.contact_id
    """)

    rows = cur.fetchall()

    data = []
    for r in rows:
        data.append({
            "name": r[0],
            "email": r[1],
            "birthday": str(r[2]),
            "group": r[3],
            "phone": r[4],
            "type": r[5]
        })

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    cur.close()
    conn.close()
    print("JSON экспортирован в output.json")

def main():
    while True:
        print("\n1. Create tables")
        print("2. Load procedures")
        print("3. Import CSV")
        print("4. Add contact")
        print("5. Add phone")
        print("6. Search")
        print("7. Export JSON")
        print("0. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            execute_sql_file("schema.sql")

        elif choice == "2":
            execute_sql_file("procedures.sql")

        elif choice == "3":
            import_csv("contacts.csv")

        elif choice == "4":
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            birthday = input("Birthday (YYYY-MM-DD): ").strip()
            add_contact(name, email, birthday)

        elif choice == "5":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            ptype = input("Type (home/work/mobile): ").strip()
            add_phone(name, phone, ptype)

        elif choice == "6":
            q = input("Search: ").strip()
            search(q)

        elif choice == "7":
            export_json("output.json")

        elif choice == "0":
            print("Программа закрыта")
            break

        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()