from repository import Repository

class Testdaten:
    """Klasse für die Erstellung und Verwaltung von Testdaten"""
    def __init__(self, repository: Repository):
        """Erstellung einer Testdaten-Instanz
          
        Args:
            repository: Repository-Objekt zur Kommunikation mit der Datenbank
        """
        self.repository = repository
    
    def erzeuge_testdaten(self) -> None:
        """Erstellen von Testdaten"""
        cursor = self.repository.connection.cursor()
        cursor.execute("INSERT OR IGNORE INTO studiengang (id, name, abschluss, regelstudienzeit) VALUES (1, 'Softwareentwicklung', 'BACHELOR', 6)")
        cursor.execute("INSERT OR IGNORE INTO student (id, name, matrikelnummer, studienbeginn, studiengang_id) VALUES (1, 'Max Mustermann', 'MN12345ABC', '2026-10-01', 1)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (1, 'Programmieren', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES(2, 'Datenbanken', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (3, 'Netzwerke', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (4, 'Architektur', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (5, 'IT-Infrastruktur', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (6, 'Cloud', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (7, 'Algorithmen', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES(8, 'Requirements Engineering', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (9, 'Webanwendungen', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (10, 'Spezifikation', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (11, 'mobile Anwendungen', 5)")
        cursor.execute("INSERT OR IGNORE INTO modul (id, name, ects) VALUES (12, 'IT-Sicherheit', 5)")
        cursor.execute("INSERT OR IGNORE INTO semester (id, nummer, studiengang_id) VALUES(1, 1, 1)")
        cursor.execute("INSERT OR IGNORE INTO semester (id, nummer, studiengang_id) VALUES(2, 2, 1)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(1, 1)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(1, 2)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(1, 3)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(1, 4)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(1, 5)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(1, 6)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(2, 7)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(2, 8)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(2, 9)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(2, 10)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(2, 11)")
        cursor.execute("INSERT OR IGNORE INTO semester_modul (semester_id, modul_id) VALUES(2, 12)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (1, 'KLAUSUR', 1)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (2, 'KLAUSUR', 2)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (3, 'KLAUSUR', 3)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (4, 'PRAESENTATION', 4)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (5, 'KLAUSUR', 5)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (6, 'WORKBOOK', 5)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (7, 'PORTFOLIO', 6)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (8, 'KLAUSUR', 7)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (9, 'KLAUSUR', 8)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (10, 'KLAUSUR', 9)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (11, 'PRAESENTATION', 10)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (12, 'KLAUSUR', 11)")
        cursor.execute("INSERT OR IGNORE INTO pruefungsleistung (id, pruefungsart, modul_id) VALUES (13, 'WORKBOOK', 12)")
        cursor.execute("INSERT OR IGNORE INTO belegung (id, belegt_am, modul_id, student_id) VALUES(1, '2026-01-01', 1, 1)")
        cursor.execute("INSERT OR IGNORE INTO belegung (id, belegt_am, modul_id, student_id) VALUES(2, '2026-01-01', 2, 1)")
        cursor.execute("INSERT OR IGNORE INTO belegung (id, belegt_am, modul_id, student_id) VALUES(3, '2026-01-01', 3, 1)")
        cursor.execute("INSERT OR IGNORE INTO ergebnis (id, note, versuch, pruefungsart, pruefungsdatum, belegung_id) VALUES(1, 2.0, 1, 'KLAUSUR', '2026-02-02', 1)")
        cursor.execute("INSERT OR IGNORE INTO ergebnis (id, note, versuch, pruefungsart, pruefungsdatum, belegung_id) VALUES(2, 5.0, 1,'KLAUSUR', '2026-03-03', 2)")
        cursor.execute("INSERT OR IGNORE INTO ergebnis (id, note, versuch, pruefungsart, pruefungsdatum, belegung_id) VALUES(3, 4.0, 2, 'KLAUSUR', '2026-04-04', 2)")
        cursor.execute("INSERT OR IGNORE INTO ergebnis (id, note, versuch, pruefungsart, pruefungsdatum, belegung_id) VALUES(4, 5.0, 1, 'KLAUSUR', '2026-04-04', 3)")

        cursor.execute("UPDATE student SET studienbeginn = '2026-01-01' WHERE id = 1")
            
        self.repository.connection.commit()