import sqlite3

def create_db():
    # Читаємо файл зі структурою
    with open('study.sql', 'r') as f:
        sql = f.read()

    # Створюємо підключення до бази (файл university.db з'явиться сам)
    with sqlite3.connect('university.db') as con:
        cur = con.cursor()
        cur.executescript(sql)
        print("Базу даних створено!")

if __name__ == "__main__":
    create_db()