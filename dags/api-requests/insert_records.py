import psycopg2
from psycopg2.extras import Json
from api_request import fetch_data

def connect_to_db():
    print("Connecting to the PostgresSQL database....")
    try:
        conn = psycopg2.connect(
            host="host.docker.internal",
            port=5432,
            dbname="db",
            user="db_user",
            password="qwerty"
        )
        return conn
    except psycopg2.Error as e:
        print(f"Database connection failed: {e}")
        raise

def create_table(conn):
    print("Creating table if not exist...")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS db;
            CREATE TABLE IF NOT EXISTS db.raw_weather_data(
                    id SERIAL PRIMARY KEY,
                    city TEXT,
                    temperature FLOAT,
                    weather_descriptions TEXT,
                    wind_speed FLOAT,
                    time TIMESTAMP,
                    inserted_at TIMESTAMP DEFAULT NOW(),
                    utc_offset TEXT,
                    data_weather_record JSON
            );
        """)
        conn.commit()
    except psycopg2.Error as e:
        print(f"Failed to create table: {e}")
        raise

def insert_records(conn, data):
    print("Inserting weather data into the database...")
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO db.raw_weather_data(
                city,
                temperature,
                weather_descriptions,
                wind_speed,
                time,
                inserted_at,
                utc_offset,
                data_weather_record                           
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s, %s)
        """, (
            location['name'],
            weather['temperature'],
            weather['weather_descriptions'],
            weather['wind_speed'],
            location['localtime'],
            location['utc_offset'],
            Json(data)))
        conn.commit()
        print("Data successfully inserted.")

    except psycopg2.Error as e:
        print(f"Inserting failed: {e}")
        raise

def main():
    try:
        data = fetch_data()
        conn = connect_to_db()
        create_table(conn)
        insert_records(conn, data)
    except Exception as e:
        print(f"An error occured during the execution: {e}")
    finally:
        if 'conn' in locals():
            conn.close()
            print("Database connection closed.")