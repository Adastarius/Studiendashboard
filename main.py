from domain.enums import Pruefungsart
from domain.modul import Modul
from domain.belegung import Belegung
import datetime
from domain.student import Student
from domain.studiengang import Studiengang
from domain.enums import Abschluss
from service import Service

m = Modul(1, "Datenbanken", 5, Pruefungsart.KLAUSUR)
m.fuege_pruefungsleistung_hinzu(Pruefungsart.PRAESENTATION)
print(len(m.pruefungsleistungen))
m.pruefungsleistungen.clear()
print(len(m.pruefungsleistungen))
sg = Studiengang("Softwareentwicklung", Abschluss.BACHELOR, 6)
m2 = Modul(2, "Programmieren", 5, Pruefungsart.KLAUSUR)

belegung = Belegung(datetime.date(2026, 1, 1), m)
print(belegung.ist_aktuell(datetime.date(2026, 4, 1)))
belegung.fuege_ergebnis_hinzu(5.0, datetime.date(2026, 5, 1))
print(belegung.ist_aktuell(datetime.date(2026, 4, 1)))
belegung.fuege_ergebnis_hinzu(3.0, datetime.date(2026, 7, 1))

s = Student(1, "Hannes", "12345", datetime.date(2026, 3, 3), sg)
belegung3 = s.buche_modul(m, datetime.date(2026, 3, 3))
belegung3.fuege_ergebnis_hinzu(3.0, datetime.date(2026, 4, 1))
belegung2 = s.buche_modul(m2, datetime.date(2026, 8, 1))
belegung2.fuege_ergebnis_hinzu(4.0, datetime.date(2026, 8, 1))

service = Service()
durchschnitt = service.berechne_durchschnitt(s)
print(durchschnitt)
print(service.berechne_gesammelte_ects(s))
print(service.berechne_abweichung(s, datetime.date(2030, 10, 5)))
print(s.bestimme_semester(datetime.date(2029, 10 , 5)))