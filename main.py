from domain.enums import Pruefungsart
from domain.modul import Modul
from domain.belegung import Belegung
import datetime
from domain.student import Student

m = Modul("Datenbanken", 5, Pruefungsart.KLAUSUR)
m.fuege_pruefungsleistung_hinzu(Pruefungsart.PRAESENTATION)
print(len(m.pruefungsleistungen))
m.pruefungsleistungen.clear()
print(len(m.pruefungsleistungen))

belegung = Belegung(datetime.date(2026, 1, 1), m)
print(belegung.ist_aktuell(datetime.date(2026, 4, 1)))
belegung.fuege_ergebnis_hinzu(5.0, datetime.date(2026, 5, 1))
print(belegung.ist_aktuell(datetime.date(2026, 4, 1)))
belegung.fuege_ergebnis_hinzu(3.0, datetime.date(2026, 7, 1))
print(belegung.ist_aktuell(datetime.date(2026, 8, 1)))
belegung.fuege_ergebnis_hinzu(4.0, datetime.date(2026, 9, 1))
s = Student("Hannes", "12345", datetime.date(2026, 3, 3))
s.buche_modul(m, datetime.date(2026, 3, 3))
belegung.fuege_ergebnis_hinzu(2.0, datetime.date(2026, 4, 1))
s.buche_modul(m, datetime.date(2026, 5, 1))