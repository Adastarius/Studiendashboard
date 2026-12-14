import datetime
from repository import Repository
from domain.enums import Pruefungsart
from service import Service
from domain.student import Student
from view import View

class Controller:
    def __init__(self, repository: Repository, service: Service, view: View):
        self.repository = repository
        self.service = service
        self.heute = datetime.date.today()
        self.view = view

    def belege_modul(self, student_id: int, modul_id: int) -> None:
        try:
            student = self.repository.lade_student(student_id)
            modul = self.repository.lade_modul(modul_id)
            belegung = student.buche_modul(modul, self.heute)
            self.repository.speichere_belegung(belegung, student_id)
        except ValueError as fehler:
            self.view.zeige_fehler(str(fehler))
        self.lade_dashboard_daten(student_id)

    def erfasse_ergebnis(self, student_id: int, modul_id: int, note: float, pruefungsdatum: datetime.date, pruefungsart: str) -> None:
        try:
            student = self.repository.lade_student(student_id)
            letzte_belegung = next((belegung for belegung in reversed(student.belegungen) if belegung.modul.id == modul_id), None)
            if letzte_belegung is None:
                raise ValueError("Es wurde keine Belegung zu dem Modul und dem Studenten gefunden.")
            ergebnis = letzte_belegung.fuege_ergebnis_hinzu(note, pruefungsdatum, Pruefungsart[pruefungsart])
            self.repository.speichere_ergebnis(ergebnis, student_id, modul_id)
        except ValueError as fehler:
            self.view.zeige_fehler(str(fehler))
        self.lade_dashboard_daten(student_id)

    def lade_dashboard_daten(self, student_id: int) -> None:
        student = self.repository.lade_student(student_id)
        daten = {}
        daten["durchschnitt"] = self.service.berechne_durchschnitt(student)
        daten["abweichung"] = self.service.berechne_abweichung(student, self.heute)
        daten["gesammelte_ects"] = self.service.berechne_gesammelte_ects(student)
        daten["name"] = student.name
        daten["matrikelnummer"] = student.matrikelnummer
        daten["aktuelles_semester"] = student.bestimme_semester(self.heute)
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
                einzelnes_modul["status"] = self.ermittle_status_modul(student, modul.id)
                einzelnes_semester["module"].append(einzelnes_modul)
            daten["semester"].append(einzelnes_semester)
        self.view.zeige_daten(daten)

    def ermittle_status_modul(self, student: Student, modul_id: int) -> str:
        belegungen = []
        for belegung in student.belegungen:
            if belegung.modul.id == modul_id:
                belegungen.append(belegung)
        if len(belegungen) == 0:
            return "buchbar"
        elif any(belegung.ist_bestanden for belegung in belegungen):
            return "bestanden"
        elif any(belegung.ist_aktuell(self.heute) for belegung in belegungen):
            return "in Bearbeitung"
        else:
            return "buchbar"