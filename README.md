# FINAL Project: Task Manager s MySQL

## 📋 Popis projektu
Task Manager je konzolová aplikace v Pythonu, která slouží ke správě úkolů. Na rozdíl od původní verze, která uchovávala úkoly pouze v paměti, tato verze ukládá data do **MySQL databáze**. Projekt slouží jako tréninkový nástroj pro práci s databázemi, CRUD operacemi a testováním pomocí `pytest`.

---

## ✨ Funkce

### Hlavní funkce aplikace
1. **Připojení k databázi (`pripojeni_db`)**
   - Bezpečné navázání spojení s MySQL databází.

2. **Vytvoření tabulky (`vytvoreni_tabulky`)**
   - Pokud tabulka `ukoly` neexistuje, automaticky ji vytvoří.

3. **Hlavní menu (`main_menu`)**
   - Uživatelské rozhraní pro výběr operací: Přidání, Zobrazení, Aktualizace, Odstranění, Konec.

4. **Přidání úkolu (`pridej_ukol`)**
   - Zadání názvu a popisu úkolu.
   - Výchozí stav je automaticky nastaven na `Nezahájeno`.

5. **Zobrazení úkolů (`zobraz_vsechny_ukoly`)**
   - Výpis úkolů ve stavu `Nezahájeno` a `Probíhá`.

6. **Aktualizace úkolu (`aktualizuj_ukol`)**
   - Změna stavu úkolu (`Probíhá`, `Hotovo`) podle ID.

7. **Odstranění úkolu (`odstran_ukol`)**
   - Odstranění úkolu z databáze podle ID.

---

## 🛠️ Použité technologie
- **Python 3.10+**
- **MySQL** databáze (testováno s MySQL Workbench)
- **Knihovny:**
  - `mysql-connector-python`
  - `pytest`
  - `unittest`
  - `contextlib`, `io` (pro zachycení výstupu)

---

## 🧬 Struktura projektu
```
FINAL_PROJECT_TASK_MANAGER/
├── testingAcademy/
│   ├── db_utils.py                # Připojení a vytvoření tabulky
│   ├── task_manager.py           # Hlavní aplikace
│   ├── test_task_manager_pytest.py   # Testy pomocí pytestu
│   ├── test_task_manager.py      # Starší testy pomocí unittest
│   ├── test_db.py                # Pomocné testy DB
│   └── testovaci-pripady.txt     # Textový přehled testovacích scénářů
├── README.md
```

---

## 🚀 Jak spustit projekt

1. Nainstalujte potřebné knihovny:
```bash
pip install mysql-connector-python pytest
```

2. Ujistěte se, že máte běžící MySQL a vytvořenou databázi `task_manager_db`:
```sql
CREATE DATABASE task_manager_db;
```

3. Spusťte jednorázově vytvoření tabulky:
```bash
python -c "from db_utils import vytvoreni_tabulky; vytvoreni_tabulky()"
```

4. Spusťte aplikaci:
```bash
python task_manager.py
```

5. Spusťte testy:
```bash
pytest test_task_manager_pytest.py
```

---

## 🧪 Testování

Pro každou hlavní funkci byly vytvořeny testy:
- **Přidání úkolu** – pozitivní i negativní vstup (např. prázdný název).
- **Aktualizace úkolu** – např. neexistující ID, neplatný stav.
- **Odstranění úkolu** – např. pokus o smazání neexistujícího úkolu.

Testy používají buď testovací nebo hlavní databázi. Testovací data se po testu mažou.

---

## 🔧 Autor
Josef Drdlíček  
[GitHub Profil](https://github.com/Josef-Drdlicek)
