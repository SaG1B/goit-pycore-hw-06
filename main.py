import sqlite3

def execute_query(file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as f:
            sql = f.read()

        with sqlite3.connect('university.db') as con:
            cur = con.cursor()
            cur.execute(sql)
            return cur.fetchall()
    except Exception as e:
        return f"Помилка при виконанні: {e}"

# Змінюй номер тут від 1 до 12
query_number = "1" 

print(f"\n--- Результат запиту №{query_number} ---")
results = execute_query(f'query_{query_number}.sql')

if isinstance(results, list):
    if len(results) > 0:
        for row in results:
            print(row)
    else:
        print("Запит виконано успішно, але записів не знайдено (спробуй інший ID у файлі .sql)")
else:
    print(results)