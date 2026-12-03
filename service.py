from domain.student import Student
import datetime

ECTS_PRO_SEMESTER = 30
class Service:
    def __init__(self):
        pass
    
    def berechne_durchschnitt(self, student: Student) -> float | None:
        if not isinstance(student, Student):
            raise TypeError("Der Typ des Studenten ist ungültig.")
        summe_gewichtet = 0
        summe_ects = 0
        for belegung in student.belegungen:
            for ergebnis in belegung.ergebnisse:
                if ergebnis.bestanden:
                    summe_gewichtet += ergebnis.note * belegung.modul.ects
                    summe_ects += belegung.modul.ects
        if summe_ects == 0:
            return None
        durchschnitt = summe_gewichtet / summe_ects
        return durchschnitt
                
    def berechne_gesammelte_ects(self, student: Student) -> int:
        if not isinstance(student, Student):
            raise TypeError("Der Typ des Studenten ist ungültig.")
        summe_ects = 0
        for belegung in student.belegungen:
            for ergebnis in belegung.ergebnisse:
                if ergebnis.bestanden:
                    summe_ects += belegung.modul.ects
        return summe_ects

    def berechne_abweichung(self, student: Student, heute: datetime.date) -> int:
        if not isinstance(student, Student):
            raise TypeError("Der Typ des Studenten ist ungültig.")
        if not isinstance(heute, datetime.date):
            raise TypeError("Der Typ des Datums ist ungültig.")
        gesammelte_ects = self.berechne_gesammelte_ects(student)
        aktuelles_semester = student.bestimme_semester(heute)
        if aktuelles_semester > student.studiengang.regelstudienzeit:
            soll_ects = student.studiengang.regelstudienzeit * ECTS_PRO_SEMESTER
        else:
            soll_ects = (aktuelles_semester - 1) * ECTS_PRO_SEMESTER
        return gesammelte_ects - soll_ects