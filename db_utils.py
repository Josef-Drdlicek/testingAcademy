import mysql.connector
from mysql.connector import Error

def pripojeni_db():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='admin123',
            database='task_manager_db'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print("❌ Chyba při připojení k databázi:", e)
        return None

def vytvoreni_tabulky():
    spojeni = pripojeni_db()
    if spojeni is None:
        print("Nelze vytvořit tabulku – připojení selhalo.")
        return

    cursor = spojeni.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ukoly (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nazev VARCHAR(255) NOT NULL,
                popis TEXT NOT NULL,
                stav ENUM('Nezahájeno', 'Probíhá', 'Hotovo') DEFAULT 'Nezahájeno',
                datum_vytvoreni DATETIME DEFAULT CURRENT_TIMESTAMP
            );
        """)
        spojeni.commit()
        print("✅ Tabulka 'ukoly' vytvořena nebo již existuje.")
    except Error as e:
        print("❌ Chyba při vytváření tabulky:", e)
    finally:
        cursor.close()
        spojeni.close()
