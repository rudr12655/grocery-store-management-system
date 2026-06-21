import mysql.connector

__cnx = None

def get_sql_connection():
    global __cnx
    if __cnx is None:
        __cnx = mysql.connector.connect(
            user='root',
            password='08072004',
            host='127.0.0.1',
            database='gs'
        )
    return __cnx  # I have made this other Python file to modularize the code
