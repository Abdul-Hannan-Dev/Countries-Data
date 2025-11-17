import sqlite3


def get_db():
    conn = sqlite3.connect("countries.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS countries_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        official_name TEXT NOT NULL,
        common_name TEXT NOT NULL,
        currencies TEXT,
        capital TEXT,
        demonym_f TEXT,
        demonym_m TEXT,
        border_countries TEXT,
        un_member TEXT,
        continent TEXT,
        population INTEGER,
        gini TEXT,
        languages TEXT,
        flag_url TEXT
    );
    """)
    conn.commit()
    conn.close()


def insert_country_data(
    official_name,
    common_name,
    currencies,
    capital,
    demonym_f,
    demonym_m,
    border_countries,
    un_member,
    continent,
    population,
    gini,
    languages,
    flag_url
):
    conn = get_db()
    conn.execute("""
    INSERT INTO countries_data (
        official_name, common_name, currencies, capital,
        demonym_f, demonym_m, border_countries, un_member,
        continent, population, gini, languages, flag_url
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?)
    """, (
        official_name, common_name, currencies, capital,
        demonym_f, demonym_m, border_countries, un_member,
        continent, population, gini, languages, flag_url
    ))
    conn.commit()
    conn.close()

def display_data():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM countries_data')
    rows = cursor.fetchall()
    conn.close()

    data = [dict(row) for row in rows]
    return data

