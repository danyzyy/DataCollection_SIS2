import sqlite3

def create_database(db_name):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    # Создание таблицы
    c.execute('''CREATE TABLE IF NOT EXISTS hotels
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  price REAL)''')
    conn.commit()
    conn.close()

def load_data_to_db(df, db_name):
    conn = sqlite3.connect(db_name)
    df.to_sql('hotels', conn, if_exists='replace', index=False)
    conn.close()

# Пример использования
create_database('data/output.db')
load_data_to_db(hotel_data_clean, 'data/output.db')
