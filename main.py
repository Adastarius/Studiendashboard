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
print(m.pruefungsleistungen)
print(len(m.pruefungsleistungen))
sg = Studiengang("Softwareentwicklung", Abschluss.BACHELOR, 6)
m2 = Modul(2, "Programmieren", 5, Pruefungsart.KLAUSUR)

repository = Repository("database.db")
print(student)