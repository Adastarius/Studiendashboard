from domain.modul import Modul
import sqlite3
from domain.enums import Pruefungsart, Abschluss
from domain.student import Student
import datetime
from domain.studiengang import Studiengang
from domain.belegung import Belegung
from domain.ergebnis import Ergebnis
from domain.semester import Semester


class Repository:
    def __init__(self, dateipfad: str):
        self.connection = sqlite3.connect(dateipfad)
        #Einstellung um Foreign Keys zu aktivieren
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.erstelle_tabellen()

    def lade_modul(self, modul_id: int) -> Modul:
        with self.connection:
            cursor = self.connection.cursor()

            cursor.execute("SELECT id, name, ects FROM modul WHERE id = ?", (modul_id,))
            modul_data = cursor.fetchone()
            if not modul_data:
                raise ValueError("Es wurde kein Modul gefunden.")
            
            cursor.execute("SELECT pruefungsart FROM pruefungsleistung WHERE modul_id = ? ORDER BY id", (modul_id,))
            pruefungsleistungen = cursor.fetchall()
            if len(pruefungsleistungen) == 0:
                raise ValueError(f"Es wurde keine Prüfungsleistung in dem Modul {modul_id} gefunden.")
            erste_zeile, *rest = pruefungsleistungen
            pruefungsart = Pruefungsart[erste_zeile[0]]

            modul = Modul(modul_data[0], modul_data[1], modul_data[2], pruefungsart)

            for row in rest:
                pruefungsart = Pruefungsart[row[0]]
                modul.fuege_pruefungsleistung_hinzu(pruefungsart)

            return modul

    def erstelle_tabellen(self) -> None:
        cursor = self.connection.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS studiengang(id INTEGER PRIMARY KEY, name TEXT NOT NULL, abschluss TEXT NOT NULL CHECK (abschluss IN ('BACHELOR', 'MASTER')), regelstudienzeit INTEGER NOT NULL CHECK(regelstudienzeit >= 1))")
        cursor.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY, name TEXT NOT NULL, matrikelnummer TEXT NOT NULL UNIQUE, studienbeginn TEXT NOT NULL, studiengang_id INTEGER NOT NULL REFERENCES studiengang(id) ON DELETE RESTRICT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS modul(id INTEGER PRIMARY KEY, name TEXT NOT NULL, ects INTEGER NOT NULL CHECK (ects > 0))")
        cursor.execute("CREATE TABLE IF NOT EXISTS semester(id INTEGER PRIMARY KEY, nummer INTEGER NOT NULL CHECK (nummer >= 1), studiengang_id INTEGER NOT NULL REFERENCES studiengang(id) ON DELETE CASCADE, UNIQUE(studiengang_id, nummer))")
        cursor.execute("CREATE TABLE IF NOT EXISTS semester_modul(semester_id INTEGER NOT NULL REFERENCES semester(id) ON DELETE CASCADE, modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE, PRIMARY KEY(semester_id, modul_id))")
        cursor.execute("CREATE TABLE IF NOT EXISTS pruefungsleistung(id INTEGER PRIMARY KEY, pruefungsart TEXT NOT NULL CHECK (pruefungsart IN('KLAUSUR', 'PRAESENTATION', 'PORTFOLIO', 'WORKBOOK')), modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE)")
        cursor.execute("CREATE TABLE IF NOT EXISTS belegung(id INTEGER PRIMARY KEY, belegt_am TEXT NOT NULL, modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE RESTRICT, student_id INTEGER NOT NULL REFERENCES student(id) ON DELETE CASCADE)")
        cursor.execute("CREATE TABLE IF NOT EXISTS ergebnis(id INTEGER PRIMARY KEY, note REAL NOT NULL CHECK (1.0 <= note AND note <= 5.0), versuch INTEGER NOT NULL CHECK (versuch >= 1), pruefungsart TEXT NOT NULL CHECK (pruefungsart IN ('KLAUSUR', 'PRAESENTATION', 'PORTFOLIO', 'WORKBOOK')), pruefungsdatum TEXT NOT NULL, belegung_id INTEGER NOT NULL REFERENCES belegung(id) ON DELETE CASCADE, UNIQUE(belegung_id, versuch))")

        self.connection.commit()

    def schliesse_verbindung(self) -> None:
        self.connection.close()

    def lade_student(self, student_id: int) -> Student:
        with self.connection:
            cursor = self.connection.cursor()
            cursor.execute("SELECT id, name, matrikelnummer, studienbeginn, studiengang_id FROM student WHERE id = ?", (student_id, ))
            student_data = cursor.fetchone()
            if not student_data:
                raise ValueError("Es wurde kein Student mit der ID gefunden.")
            studiengang = self._lade_studiengang(student_data[4])
            student = Student(student_data[0], student_data[1], student_data[2], datetime.date.fromisoformat(student_data[3]), studiengang)
            cursor.execute("SELECT id, belegt_am, modul_id FROM belegung WHERE student_id = ? ORDER BY belegt_am, id", (student_id, ))
            belegungen = cursor.fetchall()
            for belegung_id, belegung_date, belegung_modul_id in belegungen:
                modul = self.lade_modul(belegung_modul_id)
                belegung_hinzugefuegt = student.buche_modul(modul, datetime.date.fromisoformat(belegung_date))
                cursor.execute("SELECT note, pruefungsart, pruefungsdatum FROM ergebnis WHERE belegung_id = ? ORDER BY versuch", (belegung_id, ))
                ergebnisse = cursor.fetchall()
                for ergebnis_note, ergebnis_pruefungsart, ergebnis_pruefungsdatum in ergebnisse:
                    belegung_hinzugefuegt.fuege_ergebnis_hinzu(ergebnis_note, datetime.date.fromisoformat(ergebnis_pruefungsdatum), Pruefungsart[ergebnis_pruefungsart])
            return student

    def _lade_studiengang(self, studiengang_id: int) -> Studiengang:
        with self.connection:
            cursor = self.connection.cursor()
            cursor.execute("SELECT name, abschluss, regelstudienzeit FROM studiengang WHERE id = ?", (studiengang_id, ))
            studiengang_data = cursor.fetchone()
            if not studiengang_data:
                raise ValueError("Es wurde kein Studiengang zum Studenten gefunden.")
            studiengang = Studiengang(studiengang_data[0], Abschluss[studiengang_data[1]], studiengang_data[2])
            cursor.execute("SELECT id, nummer FROM semester WHERE studiengang_id = ? ORDER BY nummer", (studiengang_id, ))
            zeilen = cursor.fetchall()
            if not zeilen:
                raise ValueError("Es wurden keine Semester zum Studiengang gefunden.")
            for (semester_id, semester_nummer) in zeilen:
                semester = Semester(semester_nummer)
                cursor.execute("SELECT modul_id FROM semester_modul WHERE semester_id = ? ORDER BY modul_id", (semester_id, ))
                module = cursor.fetchall()
                if not module:
                    raise ValueError("Es wurden keine Module für das Semester gefunden.")
                for (modul_id, ) in module:
                    modul = self.lade_modul(modul_id)
                    semester.fuege_modul_hinzu(modul)
                studiengang.fuege_semester_hinzu(semester)
            return studiengang

    def speichere_belegung(self, belegung: Belegung, student_id: int) -> None:
        if belegung.modul.id is None:
            raise ValueError("Das Modul der Belegung wurde noch nicht gespeichert (keine ID gefunden).")
        
        with self.connection:
            cursor = self.connection.cursor()
            cursor.execute("INSERT INTO belegung (belegt_am, modul_id, student_id) VALUES (?, ?, ?)", (belegung.belegt_am.isoformat(), belegung.modul.id, student_id))

    def speichere_ergebnis(self, ergebnis: Ergebnis, student_id: int, modul_id: int) -> None:
        with self.connection:
            cursor = self.connection.cursor()
            cursor.execute("SELECT id FROM belegung WHERE modul_id = ? AND student_id = ? ORDER BY belegt_am DESC, id DESC LIMIT 1", (modul_id, student_id))
            zeile = cursor.fetchone()
            if zeile is None:
                raise ValueError("Es wurde keine Belegung mit der Modul-ID des Studenten gefunden.")
            belegung_id = zeile[0]
            cursor.execute("INSERT INTO ergebnis (note, versuch, pruefungsart, pruefungsdatum, belegung_id) VALUES (?, ?, ?, ?, ?)", (ergebnis.note, ergebnis.versuch, ergebnis.pruefungsart.name, ergebnis.pruefungsdatum.isoformat(), belegung_id))