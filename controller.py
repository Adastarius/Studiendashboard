import datetime
from repository import Repository
from domain.enums import Pruefungsart
from service import Service
from domain.student import Student
from view import View

class Controller:
    """Klasse für den Controller, welcher die Koordination zwischen View, Repository und Domain-Klassen steuert"""

    def __init__(self, repository: Repository, service: Service, view: View):
        """Erstellung einer Controller-Instanz"""
        self.repository = repository
        self.service = service
        self.heute = datetime.date.today #
        self.view = view

    def belege_modul(self, student_id: int, modul_id: int) -> None:
        """Belegen eines Moduls von einem Studenten. Lädt zunächst den Studenten
        anhand der angegebenen ID, das Modul und erstellt eine Belegung, welche anschließend gespeichert wird.
        Zum Schluss wird die View aktualisiert über die Methode lade_dashboard_daten().
        
        Args:
        student_id: ID eines Studenten
        modul: Modul, welches gebucht werden soll
        
        Raises:
            ValueError: falls das Modul bereits eine aktuelle Belegung hat oder
            schon abgeschlossen ist, falls kein Student mit der ID gefunden wurde,
            falls das Modul nicht gefunden wurde
        """
        
        try:
            student = self.repository.lade_student(student_id)
            modul = self.repository.lade_modul(modul_id)
            belegung = student.buche_modul(modul, self.heute())
            self.repository.speichere_belegung(belegung, student_id)
        except ValueError as fehler:
            self.view.zeige_fehler(str(fehler))
        self.lade_dashboard_daten(student_id)

    def erfasse_ergebnis(self, student_id: int, modul_id: int, note: float, pruefungsdatum: datetime.date, pruefungsart: str) -> bool:
        """Erfassen eines Ergebnisses für eine Belegung in einem Modul. Aktualisiert anschließend das Dashboard.
        
        Args:
            student_id: ID eines Studenten
            modul_id: ID des Moduls, in dessen Belegung ein Ergebnis erfasst werden soll
            note: Note des Ergebnisses
            pruefungsdatum: Datum der Prüfung (JJJJ-MM-TT)
            pruefungsart: Art der Prüfung als String (wird in der Methode in ein Member der Enum Pruefungsart umgewandelt)
        
        Raises:
            ValueError: falls das Laden eines Studenten mit der ID, das Hinzufügen eines Ergebnisses zur Belegung
            oder das Speichern des Ergebnisses fehlerhaft war
        """
        try:
            student = self.repository.lade_student(student_id)
            #letzte Belegung in der Liste filtern (bei mehreren ist das die aktuellste)
            letzte_belegung = next((belegung for belegung in reversed(student.belegungen) if belegung.modul.id == modul_id), None)
            if letzte_belegung is None:
                raise ValueError("Es wurde keine Belegung zu dem Modul und dem Studenten gefunden.")
            ergebnis = letzte_belegung.fuege_ergebnis_hinzu(note, pruefungsdatum, Pruefungsart[pruefungsart])
            self.repository.speichere_ergebnis(ergebnis, student_id, modul_id)
        except ValueError as fehler:
            self.view.zeige_fehler(str(fehler), self.view.root.focus_get())
            return False
        self.lade_dashboard_daten(student_id)
        return True

    def lade_dashboard_daten(self, student_id: int) -> None:
        """Laden der Daten eines Studenten, um diese der View zu übergeben. Die Variable 'daten'
        ist ein Dictionary mit Infos zu einem Studenten, einer Liste aus Semestern (jedes als Dictionary)
        seines/ihres Studiengangs und einer Liste aus Modulen (ebenfalls als Dictionaries) jedes Semesters.
        
        Args:
            student_id: ID eines/einer Studierenden
        
        Raises:
            ValueError: falls ein Student mit der ID nicht gefunden wurde,
            falls Fehler bei der Berechnung der Kennzahlen im Service, bei der Berechnung des aktuellen
            Semesters oder beim Hinzufügen der Prüfungsleistungen der Module auftreten
        """
        student = self.repository.lade_student(student_id)
        daten = {}
        daten["durchschnitt"] = self.service.berechne_durchschnitt(student)
        daten["abweichung"] = self.service.berechne_abweichung(student, self.heute())
        daten["gesammelte_ects"] = self.service.berechne_gesammelte_ects(student)
        daten["name"] = student.name
        daten["matrikelnummer"] = student.matrikelnummer
        daten["aktuelles_semester"] = student.bestimme_semester(self.heute())
        daten["studiengang"] = student.studiengang.name
        daten["regelstudienzeit"] = student.studiengang.regelstudienzeit
        daten["id"] = student.id
        daten["semester"] = []
        for semester in student.studiengang.semester:
            einzelnes_semester = {}
            einzelnes_semester["nummer"] = semester.nummer
            einzelnes_semester["module"] = []
            for modul in semester.module:
                einzelnes_modul = {}
                einzelnes_modul["id"] = modul.id
                einzelnes_modul["name"] = modul.name
                einzelnes_modul["ects"] = modul.ects
                pruefungsarten = []
                for pruefungsleistung in modul.pruefungsleistungen:
                    pruefungsarten.append(pruefungsleistung.pruefungsart.name)
                einzelnes_modul["pruefungsarten"] = pruefungsarten
                einzelnes_modul["status"] = self._ermittle_status_modul(student, modul.id)
                einzelnes_modul["note"] = self._ermittle_note_modul(student, modul.id)
                einzelnes_semester["module"].append(einzelnes_modul)
            daten["semester"].append(einzelnes_semester)
        self.view.zeige_daten(daten)

    def _ermittle_status_modul(self, student: Student, modul_id: int) -> str:
        """Ermittelt den Status eines Moduls für einen Studenten.
        
        Args:
            student: Student
            modul_id: ID des Moduls
        
        Returns:
            den Status als String
        """
        belegungen = []
        for belegung in student.belegungen:
            if belegung.modul.id == modul_id:
                belegungen.append(belegung)
        if len(belegungen) == 0:
            return "buchbar"
        elif any(belegung.ist_bestanden for belegung in belegungen):
            return "bestanden"
        elif any(belegung.ist_aktuell(self.heute()) for belegung in belegungen):
            return "in Bearbeitung"
        else:
            return "buchbar"

    def _ermittle_note_modul(self, student: Student, modul_id: int) -> float | None:
        """Ermitteln der Note in einem bestandenen Modul
        
        Args:
            student: Student-Objekt
            modul_id: ID des Moduls
            
        Returns:
            Note als float oder None bei keinem bestandenen Ergebnis
        """
        for belegung in student.belegungen:
            if belegung.modul.id == modul_id:
                for ergebnis in belegung.ergebnisse:
                    if ergebnis.bestanden:
                        return ergebnis.note
        return None