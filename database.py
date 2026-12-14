import sqlite3

#Verbindung zur Datenbank/Falls Datenbank-Datei noch nicht vorhanden, wird sie erstellt
connection = sqlite3.connect("database.db")



#Für das Senden von SQL-Commands
cursor = connection.cursor()

#Tabellen erstellen
cursor.execute("CREATE TABLE IF NOT EXISTS studiengang(id INTEGER PRIMARY KEY, name TEXT NOT NULL, abschluss TEXT NOT NULL CHECK (abschluss IN ('BACHELOR', 'MASTER')), regelstudienzeit INTEGER NOT NULL CHECK(regelstudienzeit >= 1))")
cursor.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY, name TEXT NOT NULL, matrikelnummer TEXT NOT NULL UNIQUE, studienbeginn TEXT NOT NULL, studiengang_id INTEGER NOT NULL REFERENCES studiengang(id) ON DELETE RESTRICT)")
cursor.execute("CREATE TABLE IF NOT EXISTS modul(id INTEGER PRIMARY KEY, name TEXT NOT NULL, ects INTEGER NOT NULL CHECK (ects > 0))")
cursor.execute("CREATE TABLE IF NOT EXISTS semester(id INTEGER PRIMARY KEY, nummer INTEGER NOT NULL CHECK (nummer >= 1), studiengang_id INTEGER NOT NULL REFERENCES studiengang(id) ON DELETE CASCADE, UNIQUE(studiengang_id, nummer))")
cursor.execute("CREATE TABLE IF NOT EXISTS semester_modul(semester_id INTEGER NOT NULL REFERENCES semester(id) ON DELETE CASCADE, modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE, PRIMARY KEY(semester_id, modul_id))")
cursor.execute("CREATE TABLE IF NOT EXISTS pruefungsleistung(id INTEGER PRIMARY KEY, pruefungsart TEXT NOT NULL CHECK (pruefungsart IN('KLAUSUR', 'PRAESENTATION', 'PORTFOLIO', 'WORKBOOK')), modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE)")
cursor.execute("CREATE TABLE IF NOT EXISTS belegung(id INTEGER PRIMARY KEY, belegt_am TEXT NOT NULL, modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE RESTRICT, student_id INTEGER NOT NULL REFERENCES student(id) ON DELETE CASCADE)")
cursor.execute("CREATE TABLE IF NOT EXISTS ergebnis(id INTEGER PRIMARY KEY, note REAL NOT NULL CHECK (1.0 <= note AND note <= 5.0), versuch INTEGER NOT NULL CHECK (versuch >= 1), pruefungsart TEXT NOT NULL CHECK(pruefungsart IN('KLAUSUR', 'PRAESENTATION', 'PORTFOLIO', 'WORKBOOK')), belegung_id INTEGER NOT NULL REFERENCES belegung(id) ON DELETE CASCADE, UNIQUE(belegung_id, versuch))")

#Beispieldaten
cursor.execute("INSERT INTO studiengang (id, name, abschluss, regelstudienzeit) VALUES (1, 'Softwareentwicklung', 'BACHELOR', 6)")
cursor.execute("INSERT INTO student (id, name, matrikelnummer, studienbeginn, studiengang_id) VALUES (1, 'Max Mustermann', 'MN12345ABC', '2026-01-01', 1)")
cursor.execute("INSERT INTO modul (id, name, ects) VALUES (1, 'Programmieren', 5)")
cursor.execute("INSERT INTO modul (id, name, ects) VALUES(2, 'Datenbanken', 5)")
cursor.execute("INSERT INTO semester (id, nummer, studiengang_id) VALUES(1, 1, 1)")
cursor.execute("INSERT INTO semester_modul (semester_id, modul_id) VALUES(1, 1)")
cursor.execute("INSERT INTO semester_modul (semester_id, modul_id) VALUES(1, 2)")
cursor.execute("INSERT INTO pruefungsleistung (id, pruefungsart) VALUES (1, 'KLAUSUR')")
cursor.execute("INSERT INTO pruefungsleistung (id, pruefungsart) VALUES(2, 'KLAUSUR')")
cursor.execute("INSERT INTO belegung (id, belegt_am, modul_id, student_id) VALUES(1, '2026-01-01', 1, 1)")
cursor.execute("INSERT INTO belegung (id, beelgt_am, modul_id, student_id) VALUES(2, '2026-01-01', 2, 1)")
cursor.execute("INSERT INTO ergebnis (id, note, versuch, belegung_id) VALUES(1, 2.0, 1, 1)")
cursor.execute("INSERT INTO ergebnis (id, note, versuch, belegung_id) VALUES(2, 5.0, 1, 2)")
cursor.execute("INSERT INTO ergebnis (id, note, versuch, belegung_id) VALUES(3, 4.0, 2, 2)")

connection.commit()

""" cursor.execute("SELECT * FROM student")
rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.execute("SELECT * FROM ergebnis")
rows = cursor.fetchall()

for row in rows:
    print("Ergebnis:", row)

#Versuch mit derselben Nummer zu einer Prüfungsleistung eines Studenten soll abgelehnt werden
try:
    cursor.execute("INSERT INTO ergebnis VALUES(2, 75, 2.3, 1, 1, 1)")
except sqlite3.IntegrityError as fehler:
    print("Abgelehnt: ", fehler) """

connection.close()