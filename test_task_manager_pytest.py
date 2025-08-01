import pytest
from db_utils import pripojeni_db

# ✅ Pozitivní test: Přidání validního úkolu
def test_pridani_ukolu_ok():
    spojeni = pripojeni_db()
    cursor = spojeni.cursor()
    cursor.execute("INSERT INTO ukoly (nazev, popis) VALUES (%s, %s)", ("Testovací úkol", "Popis testu"))
    spojeni.commit()
    cursor.execute("SELECT * FROM ukoly WHERE nazev = %s", ("Testovací úkol",))
    vysledek = cursor.fetchone()
    assert vysledek is not None
    cursor.execute("DELETE FROM ukoly WHERE nazev = %s", ("Testovací úkol",))  # úklid
    spojeni.commit()
    cursor.close()
    spojeni.close()

# ❌ Negativní test: Přidání s prázdným názvem
def test_pridani_ukolu_chyba():
    spojeni = pripojeni_db()
    cursor = spojeni.cursor()
    with pytest.raises(Exception):
        cursor.execute("INSERT INTO ukoly (nazev, popis) VALUES (%s, %s)", ("", "Popis bez názvu"))
        spojeni.commit()
    cursor.close()
    spojeni.close()
