import csv
from connect import get_connection

conn = get_connection()
cur = conn.cursor()



def create_table():
    cur.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id SERIAL PRIMARY KEY,
            first_name VARCHAR(100) NOT NULL,
            phone VARCHAR(20) UNIQUE NOT NULL
        )
    """)
    conn.commit()



def insert_from_csv(file_path):
    with open(file_path, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                cur.execute(
                    "INSERT INTO contacts (first_name, phone) VALUES (%s, %s)",
                    (row['first_name'], row['phone'])
                )
            except Exception as e:
                print("Error inserting:", row, "|", e)
    conn.commit()
    print("CSV import complete.")


def insert_from_console():
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    try:
        cur.execute(
            "INSERT INTO contacts (first_name, phone) VALUES (%s, %s)",
            (name, phone)
        )
        conn.commit()
        print("Contact added.")
    except Exception as e:
        print("Error:", e)



def update_contact():
    name = input("Enter current name: ")
    new_name = input("New name (leave blank to skip): ")
    new_phone = input("New phone (leave blank to skip): ")

    if new_name:
        cur.execute(
            "UPDATE contacts SET first_name=%s WHERE first_name=%s",
            (new_name, name)
        )

    if new_phone:
        cur.execute(
            "UPDATE contacts SET phone=%s WHERE first_name=%s",
            (new_phone, name)
        )

    conn.commit()
    print("Contact updated.")


# ------------------ SEARCH ------------------
def search_by_name():
    name = input("Enter name: ")
    cur.execute(
        "SELECT * FROM contacts WHERE first_name ILIKE %s",
        ('%' + name + '%',)
    )
    rows = cur.fetchall()
    for row in rows:
        print(row)


def search_by_prefix():
    prefix = input("Enter phone prefix: ")
    cur.execute(
        "SELECT * FROM contacts WHERE phone LIKE %s",
        (prefix + '%',)
    )
    rows = cur.fetchall()
    for row in rows:
        print(row)


def delete_contact():
    choice = input("Delete by (1) name or (2) phone: ")

    if choice == '1':
        name = input("Enter name: ")
        cur.execute("DELETE FROM contacts WHERE first_name=%s", (name,))
    elif choice == '2':
        phone = input("Enter phone: ")
        cur.execute("DELETE FROM contacts WHERE phone=%s", (phone,))

    conn.commit()
    print("Deleted.")


def menu():
    create_table()

    while True:
        print("\nPhoneBook Menu")
        print("1. Import from CSV")
        print("2. Add contact")
        print("3. Update contact")
        print("4. Search by name")
        print("5. Search by phone prefix")
        print("6. Delete contact")
        print("7. Exit")

        choice = input("Choose: ")

        if choice == '1':
            insert_from_csv("contacts.csv")
        elif choice == '2':
            insert_from_console()
        elif choice == '3':
            update_contact()
        elif choice == '4':
            search_by_name()
        elif choice == '5':
            search_by_prefix()
        elif choice == '6':
            delete_contact()
        elif choice == '7':
            break


if __name__ == "__main__":
    menu()