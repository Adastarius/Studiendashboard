# Studiendashboard
Das Studiendashboard zeigt Informationen zum Studierenden, Kennzahlen und eine Liste der Semester inklusive der Module
des Studiengangs. Neben den Modulen werden Informationen wie die Note, ECTS oder Status angezeigt. Über den Button "buchen"
kann ein Modul belegt werden, über Ergebnis erfassen kann eine Prüfung mit Note und Datum erfasst werden. Der Student, der auf dem
Dashboard angezeigt wird, wird über die Student-ID bestimmt, welche als Argument in der Controller-Methode lade_dashboard_daten()
angegeben wird.

Installationsanleitung (Windows):
1. Öffnen eines Terminals
2. Ordner erstellen, in dem das Programm gespeichert werden soll (mkdir Ordnername)
3. folgenden Befehl in dem Ordner ausführen: git clone https://github.com/Adastarius/Studiendashboard.git
4. zum Erstellen einer virtuellen Umgebung: python -m venv dashboard
5. zum Starten des Programms: python3 application.py