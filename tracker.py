import sqlite3
from datetime import datetime

DB_NAME = "proptech_leads.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS properties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            address TEXT NOT NULL,
            city TEXT NOT NULL,
            list_price REAL NOT NULL,
            status TEXT DEFAULT 'Active',
            client_name TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_property(address, city, list_price, status, client_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO properties (address, city, list_price, status, client_name, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """,
        (
            address,
            city,
            list_price,
            status,
            client_name,
            datetime.now().strftime("%Y-%m-%d"),
        ),
    )
    conn.commit()
    conn.close()


def view_properties(status_filter=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if status_filter:
        cursor.execute(
            "SELECT * FROM properties WHERE status = ?", (status_filter,)
        )
    else:
        cursor.execute("SELECT * FROM properties")
    rows = cursor.fetchall()
    conn.close()
    return rows


def update_status(property_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE properties SET status = ? WHERE id = ?",
        (new_status, property_id),
    )
    conn.commit()
    conn.close()


def seed_sample_data():
    if not view_properties():
        add_property(
            "1402 NW Elm Ave", "Lawton, OK", 185000, "Active", "Sarah Jenkins"
        )
        add_property(
            "819 SW Lee Blvd", "Lawton, OK", 229000, "Pending", "Marcus Vance"
        )
        add_property(
            "3105 NE Cache Rd", "Lawton, OK", 315000, "Active", "Elena Rostova"
        )


def main():
    init_db()
    seed_sample_data()

    while True:
        print("\n--- PropTech Property & Client Lead Tracker ---")
        print("1. View All Listings")
        print("2. Filter Listings by Status (Active / Pending / Closed)")
        print("3. Add New Property Listing")
        print("4. Update Listing Status")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            for row in view_properties():
                print(
                    f"ID: {row[0]} | {row[1]}, {row[2]} | ${row[3]:,.2f} | Status: {row[4]} | Client: {row[5]}"
                )
        elif choice == "2":
            status = input("Enter status (Active, Pending, Closed): ").strip()
            for row in view_properties(status):
                print(
                    f"ID: {row[0]} | {row[1]}, {row[2]} | ${row[3]:,.2f} | Status: {row[4]} | Client: {row[5]}"
                )
        elif choice == "3":
            addr = input("Street Address: ").strip()
            city = input("City, State: ").strip()
            price = float(input("List Price: ").strip())
            status = input("Status (Active/Pending/Closed): ").strip()
            client = input("Assigned Client Name: ").strip()
            add_property(addr, city, price, status, client)
            print("Listing added successfully.")
        elif choice == "4":
            prop_id = int(input("Enter Property ID to update: ").strip())
            new_stat = input("Enter new status: ").strip()
            update_status(prop_id, new_stat)
            print("Status updated.")
        elif choice == "5":
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
