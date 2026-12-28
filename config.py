import mysql.connector
DB_CONFIG = {'host':'localhost','port':3306,'user':'root','password':'examly','database':'medtrack_db'}
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)
