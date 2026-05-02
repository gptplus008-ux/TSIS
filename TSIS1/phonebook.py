import csv
import json
import sys
from datetime import date, datetime
from connect import get_connection


def _fmt_date(d):
    # Датаны форматтау
    return d.strftime("%Y-%m-%d") if d else "—"


def _fmt_contact(row, phones=None):
    # Контактты шығару
    print(f"\n  ID       : {row['id']}")
    print(f"  Имя      : {row['name']}")
    print(f"  Email    : {row.get('email') or '—'}")
    print(f"  День рожд: {_fmt_date(row.get('birthday'))}")
    print(f"  Группа   : {row.get('group_name') or '—'}")
    if phones:
        for p in phones:
            print(f"  Телефон  : {p['phone']}  [{p['type']}]")
    print(f"  Добавлен : {_fmt_date(row.get('created_at'))}")


def _get_phones(conn, contact_id):
    # Телефондарды алу
    with conn.cursor() as cur:
        cur.execute(
            "SELECT phone, type FROM phones WHERE contact_id = %s ORDER BY id",
            (contact_id,)
        )
        rows = cur.fetchall()
    return [{"phone": r[0], "type": r[1]} for r in rows]


def _row_to_dict(cur, row):
    # Row → dict
    cols = [d[0] for d in cur.description]
    return dict(zip(cols, row))


def add_contact(conn):
    # Контакт қосу
    print("\n── Добавить контакт ──")
    name = input("Имя: ").strip()
    if not name:
        print("Имя не может быть пустым.")
        return

    email    = input("Email: ").strip() or None
    birthday = input("Дата: ").strip() or None
    group    = input("Группа: ").strip() or None

    group_id = None
    if group:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM groups WHERE name ILIKE %s", (group,))
            row = cur.fetchone()
            if row:
                group_id = row[0]
            else:
                cur.execute("INSERT INTO groups (name) VALUES (%s) RETURNING id", (group,))
                group_id = cur.fetchone()[0]

    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO contacts (name, email, birthday, group_id)
                   VALUES (%s, %s, %s, %s) RETURNING id""",
                (name, email, birthday, group_id)
            )
            contact_id = cur.fetchone()[0]
        conn.commit()
        print(f"Сақталды (id={contact_id}).")
    except Exception as e:
        conn.rollback()
        print(f"Қате: {e}")
        return

    # Телефон қосу
    while True:
        phone = input("Номер: ").strip()
        if not phone:
            break
        ptype = input("Тип: ").strip() or "mobile"
        if ptype not in ("home", "work", "mobile"):
            ptype = "mobile"
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO phones (contact_id, phone, type) VALUES (%s, %s, %s)",
                    (contact_id, phone, ptype)
                )
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Телефон қате: {e}")


def search_contacts(conn):
    # Іздеу
    print("\n── Поиск ──")
    query = input("Поиск: ").strip()
    if not query:
        return
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM search_contacts(%s)", (query,))
        rows = cur.fetchall()
        if not rows:
            print("Табылмады.")
            return
        for row in rows:
            d = _row_to_dict(cur, row)
            phones = _get_phones(conn, d["id"])
            _fmt_contact(d, phones)


def export_json(conn):
    # JSON экспорт
    print("\n── Экспорт ──")
    filename = input("Файл: ").strip() or "contacts.json"

    with conn.cursor() as cur:
        cur.execute("SELECT * FROM contacts")
        contacts = [_row_to_dict(cur, row) for row in cur.fetchall()]

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)

    print("Экспорт дайын.")


def import_json(conn):
    # JSON импорт
    print("\n── Импорт ──")
    filename = input("Файл: ").strip()
    try:
        with open(filename, encoding="utf-8") as f:
            contacts = json.load(f)
    except:
        print("Файл қате.")
        return

    for c in contacts:
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO contacts (name, email) VALUES (%s,%s)",
                    (c.get("name"), c.get("email"))
                )
            conn.commit()
        except:
            conn.rollback()

    print("Импорт дайын.")


def main():
    # Негізгі функция
    try:
        conn = get_connection()
    except Exception as e:
        print(f"Қосылу қате: {e}")
        sys.exit(1)

    print("База қосылды.")

    while True:
        print("1. Қосу  2. Іздеу  3. Экспорт  4. Импорт  0. Шығу")
        choice = input("Таңдау: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            add_contact(conn)
        elif choice == "2":
            search_contacts(conn)
        elif choice == "3":
            export_json(conn)
        elif choice == "4":
            import_json(conn)
        else:
            print("Қате команда.")

    conn.close()


if __name__ == "__main__":
    main()