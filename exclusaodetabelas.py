import mysql.connector

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Senai125@",
    "database": "reservadesalassenaidiadema",
}

def drop_tables():
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    try:
        cursor.execute("DROP TABLE IF EXISTS logins;")
        cursor.execute("DROP TABLE IF EXISTS cadastros;")
        cursor.execute("DROP TABLE IF EXISTS reservas;")
        cursor.execute("DROP TABLE IF EXISTS salas;")

        connection.commit()
        print("As tabelas foram excluídas com sucesso!")
    except mysql.connector.Error as err:
        print(f"Houve algum erro! Verifique-o: {err}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

drop_tables()