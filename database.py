import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "sistema_biblioteca"
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)