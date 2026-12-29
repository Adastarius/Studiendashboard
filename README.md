# Studiendashboard
Das Studiendashboard zeigt Informationen zum Studierenden, Kennzahlen und eine Liste der Semester inklusive der Module
des Studiengangs. Neben den Modulen werden Informationen wie die Note, ECTS oder Status angezeigt. Über den Button "buchen"
kann ein Modul belegt werden, über Ergebnis erfassen kann eine Prüfung mit Note und Datum erfasst werden. Der Student, der auf dem
Dashboard angezeigt wird, wird über die Student-ID bestimmt, welche als Argument in der Controller-Methode lade_dashboard_daten()
angegeben wird.

Installationsanleitung für Windows, Voraussetzung Python 3.10 oder neuer:
1. Öffnen eines Terminals
2. folgenden Befehl ausführen, um den Projektordner mit dem Programm herunterzuladen: git clone https://github.com/Adastarius/Studiendashboard.git
3. Wechseln in den Projekt-Ordner "Studiendashboard" mit: cd Studiendashboard
4. zum Erstellen einer virtuellen Umgebung: python -m venv .venv
5. Befehl zum Aktivieren der virtuellen Umgebung: .venv\Scripts\ativate.bat
6. zum Starten des Programms: python application.py

Beim ersten Starten des Programms wird eine Datenbank erstellt und mit Testdaten befüllt.
Dabei werden ein Student, ein Studiengang, Semester, Module, Prüfungsleistungen, Belegungen und Ergebnisse erstellt.
Der Studiengang enthält zur Veranschaulichung zwei Semester mit jeweils 6 Modulen.