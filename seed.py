import sqlite3
from faker import Faker
import random
from datetime import datetime, timedelta

# 1. Налаштування (створюємо "генератор" випадкових даних)
fake = Faker('uk_UA')

def seed_db():
    # 2. Підключаємося до бази даних
    with sqlite3.connect('university.db') as con:
        cur = con.cursor()

        # 3. Наповнюємо групи
        groups = ['Група А', 'Група Б', 'Група В']
        for group in groups:
            cur.execute("INSERT INTO groups (name) VALUES (?)", (group,))

        # 4. Наповнюємо викладачів (5 осіб)
        teachers = [fake.name() for _ in range(5)]
        for teacher in teachers:
            cur.execute("INSERT INTO teachers (fullname) VALUES (?)", (teacher,))

        # 5. Наповнюємо предмети (прив'язуємо до випадкового викладача)
        subjects = ['Вища математика', 'Програмування Python', 'Дискретна математика', 
                    'Англійська мова', 'Фізика', 'Історія України']
        for sub in subjects:
            cur.execute("INSERT INTO subjects (name, teacher_id) VALUES (?, ?)", 
                        (sub, random.randint(1, 5)))

        # 6. Наповнюємо студентів (40 осіб)
        for _ in range(40):
            cur.execute("INSERT INTO students (fullname, group_id) VALUES (?, ?)", 
                        (fake.name(), random.randint(1, 3)))

        # 7. Наповнюємо оцінки
        cur.execute("SELECT id FROM students")
        student_ids = [row[0] for row in cur.fetchall()]
        
        cur.execute("SELECT id FROM subjects")
        subject_ids = [row[0] for row in cur.fetchall()]

        for s_id in student_ids:
            # Кожному студенту даємо від 15 до 20 випадкових оцінок
            for _ in range(random.randint(15, 20)):
                cur.execute("""
                    INSERT INTO grades (student_id, subject_id, grade, date_received) 
                    VALUES (?, ?, ?, ?)
                """, (s_id, random.choice(subject_ids), random.randint(4, 12), fake.date_this_year()))

        con.commit()
        print("Базу даних успішно заповнено!")

if __name__ == "__main__":
    seed_db()