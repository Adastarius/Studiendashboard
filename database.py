import sqlite3

#Verbindung zur Datenbank/Falls Datenbank-Datei noch nicht vorhanden, wird sie erstellt
connection = sqlite3.connect("database.db")

#Einstellung um Foreign Keys zu aktivieren
connection.execute("PRAGMA foreign_keys = ON")

#Für das Senden von SQL-Commands
cursor = connection.cursor()

#Tabellen erstellen
cursor.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY, name TEXT NOT NULL, matrikelnummer TEXT NOT NULL UNIQUE)")
cursor.execute("CREATE TABLE IF NOT EXISTS studiengang(id INTEGER PRIMARY KEY, name TEXT NOT NULL, abschluss TEXT NOT NULL)")
cursor.execute("CREATE TABLE IF NOT EXISTS semester(id INTEGER PRIMARY KEY, nummer INTEGER NOT NULL)")
cursor.execute("CREATE TABLE IF NOT EXISTS modul(id INTEGER PRIMARY KEY, name TEXT NOT NULL, ects INTEGER NOT NULL, tutor TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS pruefungsleistung(id INTEGER PRIMARY KEY, art TEXT NOT NULL, gesamtpunktzahl INTEGER NOT NULL, modul_id INTEGER NOT NULL UNIQUE REFERENCES modul(id))")
cursor.execute("CREATE TABLE IF NOT EXISTS ergebnis(id INTEGER PRIMARY KEY, erreichte_punkte REAL, note REAL, versuch INTEGER NOT NULL CHECK (versuch >= 1), student_id INTEGER NOT NULL REFERENCES student(id), pruefungsleistung_id INTEGER NOT NULL REFERENCES pruefungsleistung(id), UNIQUE (student_id, pruefungsleistung_id, versuch))")


#Beispieldaten
cursor.execute("INSERT OR IGNORE INTO student VALUES (1, 'Max Mustermann', 'MN12345ABC')")
cursor.execute("INSERT OR IGNORE INTO student VALUES (2, 'Anna Apfel', 'MN12345DEF')")
cursor.execute("INSERT OR IGNORE INTO studiengang VALUES (1, 'Softwareentwicklung', 'Bachelor Sc.')")
cursor.execute("INSERT OR IGNORE INTO modul VALUES (1, 'Programmieren', 5, 'H. Müller')")
cursor.execute("INSERT OR IGNORE INTO pruefungsleistung VALUES (1, 'Klausur', 100, 1)")
cursor.execute("INSERT OR IGNORE INTO ergebnis VALUES(1, 80, 2.0, 1, 1, 1)")

connection.commit()

cursor.execute("SELECT * FROM student")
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
    print("Abgelehnt: ", fehler)

connection.close()