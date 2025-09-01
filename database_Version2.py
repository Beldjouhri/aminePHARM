import sqlite3

class Database:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS medicines (name TEXT PRIMARY KEY, quantity INTEGER)"
        )

    def add_medicine(self, name, quantity):
        self.conn.execute("INSERT OR REPLACE INTO medicines (name, quantity) VALUES (?, ?)", (name, quantity))
        self.conn.commit()

    def get_all_medicines(self):
        cursor = self.conn.execute("SELECT name, quantity FROM medicines")
        return cursor.fetchall()

    def update_medicine(self, name, quantity):
        self.conn.execute("UPDATE medicines SET quantity=? WHERE name=?", (quantity, name))
        self.conn.commit()

    def delete_medicine(self, name):
        self.conn.execute("DELETE FROM medicines WHERE name=?", (name,))
        self.conn.commit()