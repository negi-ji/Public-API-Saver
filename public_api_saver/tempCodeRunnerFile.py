
import sqlite3


def init_db(db_path="weather.db"):
    conn = sqlite3.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitude REAL,
            longitude REAL,
            temperature REAL,
            humidity REAL,
            wind_speed REAL,
            time TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_weather(data, db_path="weather.db"):
    conn = sqlite3.connect(db_path)

    cursor = conn.execute("""
        INSERT INTO weather
        (latitude, longitude, temperature,
         humidity, wind_speed, time)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["latitude"],
        data["longitude"],
        data["temperature"],
        data["humidity"],
        data["wind_speed"],
        data["time"]
    ))

    record_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return record_id


def get_weather(db_path="weather.db"):
    conn = sqlite3.connect(db_path)

    cursor = conn.execute("""
        SELECT * FROM weather ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records
