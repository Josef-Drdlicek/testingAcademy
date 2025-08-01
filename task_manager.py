from db_utils import pripojeni_db

def main_menu():
    print("=" * 30)
    print("     🌟 SPRÁVCE ÚKOLŮ 🌟     ")
    print("=" * 30)
    print("1. Přidat nový úkol")
    print("2. Zobrazit všechny úkoly")
    print("3. Aktualizovat úkol")
    print("4. Odstranit úkol")
    print("5. Konec programu")
    print("=" * 30)
    while True:
        try:
            choice = int(input("👉 Vyberte možnost (1-5): "))
            if choice in [1, 2, 3, 4, 5]:
                return choice
            else:
                print("❌ Neplatná volba. Zkuste to znovu.")
        except ValueError:
            print("❌ Zadejte prosím číslo od 1 do 5.")

def pridej_ukol():
    print("\n📋 Přidání nového úkolu")
    print("=" * 30)
    nazev = input("📝 Název úkolu: ").strip()
    popis = input("✍️ Popis úkolu: ").strip()

    if not nazev or not popis:
        print("❌ Název i popis jsou povinné.")
        return

    spojeni = pripojeni_db()
    if spojeni is None:
        print("❌ Připojení selhalo.")
        return

    cursor = spojeni.cursor()
    try:
        cursor.execute("INSERT INTO ukoly (nazev, popis) VALUES (%s, %s)", (nazev, popis))
        spojeni.commit()
        print(f"✅ Úkol '{nazev}' byl úspěšně přidán!")
    except Exception as e:
        print("❌ Chyba při přidávání úkolu:", e)
    finally:
        cursor.close()
        spojeni.close()

def zobraz_vsechny_ukoly():
    print("\n📋 Seznam všech úkolů")
    print("=" * 30)
    spojeni = pripojeni_db()
    if spojeni is None:
        print("❌ Připojení selhalo.")
        return

    cursor = spojeni.cursor()
    try:
        cursor.execute("SELECT id, nazev, popis, stav FROM ukoly WHERE stav IN ('Nezahájeno', 'Probíhá')")
        vysledky = cursor.fetchall()
        if vysledky:
            for radek in vysledky:
                print(f"🆔 {radek[0]} | 📌 {radek[1]} | 📝 {radek[2]} | 📍 Stav: {radek[3]}")
        else:
            print("❌ Žádné úkoly nejsou k dispozici.")
    except Exception as e:
        print("❌ Chyba při načítání úkolů:", e)
    finally:
        cursor.close()
        spojeni.close()

def aktualizuj_ukol():
    print("\n🔄 Aktualizace stavu úkolu")
    print("=" * 30)
    spojeni = pripojeni_db()
    if spojeni is None:
        print("❌ Připojení selhalo.")
        return

    cursor = spojeni.cursor()
    try:
        cursor.execute("SELECT id, nazev, stav FROM ukoly")
        ukoly = cursor.fetchall()

        if not ukoly:
            print("❌ Nejsou žádné úkoly k aktualizaci.")
            return

        for u in ukoly:
            print(f"🆔 {u[0]} | 📌 {u[1]} | 📝 Stav: {u[2]}")

        try:
            id_ukolu = int(input("👉 Zadejte ID úkolu, který chcete aktualizovat: "))
        except ValueError:
            print("❌ Neplatné ID.")
            return

        novy_stav = input("🆕 Zadejte nový stav ('Probíhá' nebo 'Hotovo'): ").capitalize()
        if novy_stav not in ['Probíhá', 'Hotovo']:
            print("❌ Stav musí být 'Probíhá' nebo 'Hotovo'.")
            return

        cursor.execute("UPDATE ukoly SET stav = %s WHERE id = %s", (novy_stav, id_ukolu))
        if cursor.rowcount == 0:
            print("❌ Úkol s tímto ID neexistuje.")
        else:
            spojeni.commit()
            print(f"✅ Úkol s ID {id_ukolu} byl aktualizován na stav '{novy_stav}'.")
    except Exception as e:
        print("❌ Chyba při aktualizaci:", e)
    finally:
        cursor.close()
        spojeni.close()

def odstran_ukol():
    print("\n🗑️ Odstranění úkolu")
    print("=" * 30)
    zobraz_vsechny_ukoly()
    try:
        id_ukolu = int(input("👉 Zadejte ID úkolu k odstranění: "))
    except ValueError:
        print("❌ Zadejte platné číslo ID.")
        return

    spojeni = pripojeni_db()
    if spojeni is None:
        print("❌ Připojení selhalo.")
        return

    cursor = spojeni.cursor()
    try:
        cursor.execute("DELETE FROM ukoly WHERE id = %s", (id_ukolu,))
        if cursor.rowcount == 0:
            print("❌ Úkol s tímto ID neexistuje.")
        else:
            spojeni.commit()
            print(f"✅ Úkol s ID {id_ukolu} byl úspěšně odstraněn.")
    except Exception as e:
        print("❌ Chyba při mazání úkolu:", e)
    finally:
        cursor.close()
        spojeni.close()

if __name__ == "__main__":
    while True:
        volba = main_menu()
        if volba == 1:
            pridej_ukol()
        elif volba == 2:
            zobraz_vsechny_ukoly()
        elif volba == 3:
            aktualizuj_ukol()
        elif volba == 4:
            odstran_ukol()
        elif volba == 5:
            print("👋 Konec programu.")
            break
