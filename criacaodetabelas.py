import mysql.connector

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Senai125@",
    "database": "reservadesalassenaidiadema",
}

def create_tables():
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Logins (
                ID INT AUTO_INCREMENT PRIMARY KEY,
                NomedeUsuario MEDIUMTEXT,
                Senha MEDIUMTEXT
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Cadastros (
                ID INT AUTO_INCREMENT PRIMARY KEY,
                NomedeUsuario MEDIUMTEXT,
                Email MEDIUMTEXT,
                NIF MEDIUMTEXT,
                Senha MEDIUMTEXT
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Reservas (
                ID INT AUTO_INCREMENT PRIMARY KEY,
                Nome MEDIUMTEXT,
                NIF MEDIUMTEXT,
                NomedaSala MEDIUMTEXT,
                DatadeIniciodaReserva MEDIUMTEXT,
                DatadeFimdaReserva MEDIUMTEXT,
                PeriododoDiadaReserva MEDIUMTEXT
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Salas (
                ID INT AUTO_INCREMENT PRIMARY KEY,
                NomedaSalaNova MEDIUMTEXT,
                BlocodaSalaNova MEDIUMTEXT
            );
        """)

        connection.commit()
        cursor.close()
        connection.close()
        print("As tabelas foram criadas com sucesso!")
    except mysql.connector.Error as err:
        print(f"Houve algum erro! Verifique-o: {err}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

create_tables()
