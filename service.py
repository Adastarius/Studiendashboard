from domain.student import Student
import datetime

ECTS_PRO_SEMESTER = 30
class Service:
    """Klasse mit Berechnungen, welche Daten aus mehreren Domain-Klassen benötigen"""
    
    def berechne_durchschnitt(self, student: Student) -> float | None:
        """Berechnung des Durchschnitts (gewichtet nach ECTS) eines Studenten
        
        Args:
            student: Student-Objekt
            
        Returns:
            den Durchschnitt als Float oder None, wenn noch kein abgeschlossenes Modul vorliegt
            
        Raises:
            TypeError: falls der Typ des Studenten ungültig ist
        """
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
        """Berechnung der gesammelten ECTS eines Studenten
        
        Args:
            student: Student-Objekt
            
        Returns:
            Anzahl der gesammelten ECTS als Integer
            
        Raises:
            TypeError: falls der Typ des Studenten ungültig ist
        """
        if not isinstance(student, Student):
            raise TypeError("Der Typ des Studenten ist ungültig.")
        summe_ects = 0
        for belegung in student.belegungen:
            for ergebnis in belegung.ergebnisse:
                if ergebnis.bestanden:
                    summe_ects += belegung.modul.ects
        return summe_ects

    def berechne_abweichung(self, student: Student, heute: datetime.date) -> int:
        """Berechnung der Abweichung eines Studenten in ECTS. Die gesammelten ECTS
        werden mit den ECTS der vergangenen Semester verglichen. Ein positiver Wert bedeutet,
        dass der Student mehr ECTS gesammelt hat, als aus den vergangenen Semestern verlangt.
        Ein negativer Wert bedeutet, dass der Student weniger ECTS gesammelt hat, also
        im Rückstand ist. Das aktuelle Semester wird bei der Berechnung der Soll-ECTS
        nicht berücksichtigt. Die maximalen Soll-ECTS betragen Regelstudienzeit in Semestern
        multipliziert mit 30.
        
        Args:
            student: Student-Objjekt
            heute: das heutige Datum (JJJJ-MM-TT)
        
        Returns: Abweichung in ECTS
        
        Raises:
            TypeError: falls der Typ des Studenten oder des Datums ungültig ist
            ValueError: falls das Datum vor dem Studienbeginn liegt
        """
        if not isinstance(student, Student):
            raise TypeError("Der Typ des Studenten ist ungültig.")
        if not isinstance(heute, datetime.date):
            raise TypeError("Der Typ des Datums ist ungültig.")
        gesammelte_ects = self.berechne_gesammelte_ects(student)
        aktuelles_semester = student.bestimme_semester(heute)
        #wenn das aktuelle Semester über der Regelstudienzeit liegt, werden die maximalen Soll-ECTS
        #aus der Regelstudienzeit berechnet
        if aktuelles_semester > student.studiengang.regelstudienzeit:
            soll_ects = student.studiengang.regelstudienzeit * ECTS_PRO_SEMESTER
        else:
            soll_ects = (aktuelles_semester - 1) * ECTS_PRO_SEMESTER
        return gesammelte_ects - soll_ects