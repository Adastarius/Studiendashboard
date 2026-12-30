import tkinter as tk
from tkinter import messagebox
from typing import Callable
import datetime

class View:
    """Klasse für die Anzeige der Daten und Interaktion mit dem Nutzer"""
    def __init__(self, root: tk.Tk):
        """Erstellung einer View-Instanz
        
        Args:
            root: das Hauptfenster der Anwendung
        """
        self.root = root
        self.root.title("Studiendashboard")
        self.root.geometry("1200x800")
        self._erstelle_rahmen()

    def verbinde(self, on_buchen: Callable[[int, int], None], on_ergebnis_erfassen: Callable[[int, int, float, datetime.date, str], bool]) -> None:
        """Die View bekommt die Methoden für das Buchen eines Moduls bzw. das Erfassen eines Ergebnisses vom Controller,
        ohne dass sie die Methoden kennt (Interface Segregation).
        
        Args:
            on_buchen: Funktion für das Buchen eines Moduls
            on_ergebnis_erfassen: Funktion für das Erfassen eines Ergebnisses
        """
        self.on_buchen = on_buchen
        self.on_ergebnis_erfassen = on_ergebnis_erfassen

    def zeige_daten(self, daten: dict) -> None:
        """Bei jedem Aufruf werden die Elemente in den Rahmen entfernt und die Funktionen
        zur Anzeige der Daten in den Rahmen aufgerufen.
        
        Args:
            daten: Dictionary mit den Daten des Studenten
        """
        #entfernen der Elemente, um Platz für die neuen Daten zu schaffen
        for kind in self.kopfzeile_rahmen.winfo_children():
            kind.destroy()
        for kind in self.kennzahlen_rahmen.winfo_children():
            kind.destroy()
        for kind in self.module_rahmen.winfo_children():
            kind.destroy()
        self._zeige_kopf(daten)
        self._zeige_kennzahlen(daten)
        self._zeige_semester(daten)

    def _erstelle_rahmen(self) -> None:
        """Erstellt einen Hauptrahmen, in den ein Canvas eingebettet wird (links) und eine Scrollbar (rechts).
        Innerhalb der Canvas wird ein Rahmen für den Inhalt eingefügt, der jeweils einen Rahmen für die Kopfzeile,
        die Kennzahlen und die Semester mit den Modulen bekommt"""
        self.main_frame = tk.Frame(self.root)
        self.main_frame.grid(row = 0, column = 0, sticky = "nsew")
        self.root.columnconfigure(0, weight = 1)
        self.root.rowconfigure(0, weight = 1)

        #Teil des Hauptfensters neben der Scrollbar
        self.canvas = tk.Canvas(self.main_frame)
        self.canvas.pack(fill = "both", expand = True, side = "left")

        #Teil des Hauptfensters neben dem Canvas
        self.scrollbar = tk.Scrollbar(self.main_frame, orient = "vertical", command = self.canvas.yview)
        self.scrollbar.pack(fill = "y", side = "right")
        self.canvas.configure(yscrollcommand = self.scrollbar.set)

        #Rahmen für den Inhalt
        self.inhalt = tk.Frame(self.canvas)
        #um den Inhaltsrahmen für die Anpassung der Breite zu referenzieren, wird dessen ID benötigt
        self.inhalt_id = self.canvas.create_window((0, 0), window = self.inhalt, anchor = "nw")
        self.inhalt.columnconfigure(0, weight = 1)
        self.kopfzeile_rahmen = tk.Frame(self.inhalt)
        self.kopfzeile_rahmen.grid(row = 0, sticky = "ew")
        #Aufteilung der Spalten über die gesamte Breite des Rahmens
        self.kopfzeile_rahmen.columnconfigure((0, 1, 2), weight = 1, uniform = "kennzahlen")
        self.kennzahlen_rahmen = tk.Frame(self.inhalt)
        self.kennzahlen_rahmen.grid(row = 1, sticky = "ew")
        self.kennzahlen_rahmen.columnconfigure((0, 1, 2), weight = 1, uniform = "kennzahlen")
        self.module_rahmen = tk.Frame(self.inhalt)
        self.module_rahmen.grid(row = 2, sticky="ew")
        
        #wenn sich die Größe des inneren Rahmens ändert, wird der Scrollbereich des Canvas angepasst
        self.inhalt.bind("<Configure>", lambda e: self.canvas.configure(scrollregion = self.canvas.bbox("all")))
        #wenn sich die Größe des Canvas ändert, wird die Breite des inneren Rahmens auch angepasst
        self.canvas.bind("<Configure>", self._passe_breite_an)

        #Scrollen mit dem Mausrad
        self.canvas.bind_all("<MouseWheel>", self._scrollen)

    def _passe_breite_an(self, event: tk.Event) -> None:
        """passt die Breite eines Rahmens an die Breite des Canvas an
        
        Args:
            event: über das Ereignis <Configure> meldet das Canvas eine Größenänderung,
            event.width liefert die Breite
        """
        self.canvas.itemconfigure(self.inhalt_id, width = event.width)

    def _scrollen(self, event: tk.Event) -> None:
        """Scrollen mit dem Masurad
        
        Args:
            event: ein Mouse-Event"""
        self.canvas.yview_scroll(-int(event.delta / 120), "units")

    def _zeige_kopf(self, daten: dict) -> None:
        """Erstellt Label für die Studenteninfos im Kopfzeilen-Rahmen
        
        Args:
            daten: Dictionary mit den Studenteninfos
        """
        tk.Label(self.kopfzeile_rahmen, text = f"Hallo {daten['name']}", font = ("TkDefaultFont", 11, "bold")).grid(row = 0, column = 0, columnspan = 3)
        tk.Label(self.kopfzeile_rahmen, text = f"Matrikelnummer: {daten['matrikelnummer']}").grid(row = 1, column = 0, pady = 50)
        tk.Label(self.kopfzeile_rahmen, text = f"Studiengang: {daten['studiengang']}").grid(row = 1, column = 1, pady = 50)
        tk.Label(self.kopfzeile_rahmen, text = f"Aktuelles Semester: {daten['aktuelles_semester']}").grid(row = 1, column = 2, pady = 50)

    def _zeige_kennzahlen(self, daten: dict) -> None:
        """Erstellt Label für die Anzeige von Durchschnitt, Abweichung und gesammelten ECTS im Kennzahlen-Rahmen
        
        Args:
            daten: Dictionary mit Studenteninfos
        """
        abweichung = daten["abweichung"]
        farbe = "red" if abweichung < 0 else "green"
        tk.Label(self.kennzahlen_rahmen, text = f"Durchschnitt: {self._formatiere_durchschnitt(daten['durchschnitt'])}").grid(row = 0, column = 0, padx = 50, pady = 50)
        tk.Label(self.kennzahlen_rahmen, text = f"Gesammelte ECTS: {daten['gesammelte_ects']}/{daten['regelstudienzeit'] * 30}").grid(row = 0, column = 1, padx = 50, pady = 50)
        abweichung_rahmen = tk.Frame(self.kennzahlen_rahmen)
        abweichung_rahmen.grid(row = 0, column = 2, padx = 50, pady = 50)
        tk.Label(abweichung_rahmen, text = f"Abweichung: {daten['abweichung']:+d} ECTS", fg = farbe).grid(row = 0, column = 0)
        tk.Button(abweichung_rahmen, text = "ⓘ", command = self.zeige_hinweis, relief = "flat").grid(row = 0, column = 1)

    def _zeige_semester(self, daten: dict) -> None:
        """Erstellt für jedes Semester in 'daten' ein Label und ruft für jedes darin enthaltene Modul _zeige_modul() auf
        
        Args:
            daten: Dictionary mit den Studenteninfos
        """
        zeile = 0
        for semester in daten['semester']:
            tk.Label(self.module_rahmen, text = f"{semester['nummer']}. Semester", font = ("TkDefaultFont", 11, "bold")).grid(row = zeile, column = 0)
            zeile += 1
            for modul in semester['module']:
                self._zeige_modul(self.module_rahmen, zeile, modul, daten['id'])
                zeile += 1

    def _zeige_modul(self, parent: tk.Frame, zeile: int, modul: dict, student_id: int) -> None:
        """Erstellt für jedes Modul Label und Buttons im übergebenen Rahmen
        
        Args:
            parent: Rahmen, in welchen die Elemente eingefügt werden sollen
            zeile: Zeile im Grid-Layout
            modul: Daten des Moduls
            student_id: ID des Studenten
        """
        tk.Label(parent, text = modul['name']).grid(row = zeile, column = 0, padx = 20, pady = 20, sticky = "w")
        tk.Label(parent, text = f"ECTS: {modul['ects']}").grid(row = zeile, column = 1, padx = 40, pady = 20)
        tk.Label(parent, text = f"Note: {self._formatiere_note(modul['note'])}").grid(row = zeile, column = 2, padx = 40, pady = 20)
        tk.Label(parent, text = f"Status: {modul['status']}").grid(row = zeile, column = 3, padx = 40, pady = 20)
        if modul['status'] == "buchbar":
            tk.Button(parent, text = "Buchen", command = lambda mid = modul['id']: self.on_buchen(student_id, mid)).grid(row = zeile, column = 4)
        if modul['status'] == "in Bearbeitung":
            tk.Button(parent, text= "Ergebnis erfassen", command = lambda m = modul: self.oeffne_ergebnis_dialog(student_id, m)).grid(row = zeile, column = 4)

    def _formatiere_durchschnitt(self, durchschnitt: float | None) -> str:
        """Formatierung des Durchschnitts
        
        Args:
            durchschnitt: Durchschnitt als Float oder None (bei keinem abgeschlossenen Modul)

        Returns:
            Durchschnitt als Text mit Komma oder "-" bei None
        """
        if durchschnitt is None:
            return "-"
        return f"{durchschnitt:.2f}".replace(".", ",")

    def _formatiere_note(self, note: float | None) -> str:
        """Formatieren der Note
        
        Args:
            note
            
        Returns: Note als Text mit Komma oder "-" bei None
        """
        if note is None:
            return "-"
        return f"{note:.1f}".replace(".", ",")
    
    def oeffne_ergebnis_dialog(self, student_id: int, modul: dict) -> None:
        """Erstellen eines Dialog-Fensters für das Erfassen eines Ergebnisses
        
        Args:
            student_id: ID des Studenten
            modul: Daten des Moduls
        """
        dialog = tk.Toplevel(self.root)
        dialog.title("Ergebnis erfassen")
        dialog.transient(self.root) #Anzeigen des Dialog-Fensters vor dem Hauptfenster

        def speichern() -> None:
            """Speichern eines Ergebnisses mit den Nutzereingaben
            
            Raises:
                ValueError: falls ein Fehler in den Nutzereingaben vorliegt
            """
            try:
                note = float(note_input.get().strip().replace(",", "."))
                datum = datetime.date.fromisoformat(datum_input.get())
                art = variable.get()
            except ValueError as fehler:
                self.zeige_fehler(str(fehler), dialog)
                return
            if self.on_ergebnis_erfassen(student_id, modul['id'], note, datum, art):
                dialog.destroy()
            
        tk.Label(dialog, text = "Note").grid(row = 0, column = 0, padx = 20, pady = 20)
        note_input = tk.Entry(dialog)
        note_input.grid(row = 0, column = 1)

        tk.Label(dialog, text = "Datum").grid(row = 1, column = 0, padx = 20, pady = 20)
        datum_input = tk.Entry(dialog)
        datum_input.insert(0, datetime.date.today().isoformat())
        datum_input.grid(row = 1, column = 1)

        tk.Label(dialog, text = "Prüfungsart").grid(row = 2, column = 0, padx = 20, pady = 20)
        variable = tk.StringVar(value = modul['pruefungsarten'][0])
        art_input = tk.OptionMenu(dialog, variable, *modul['pruefungsarten'])
        art_input.grid(row = 2, column = 1)

        tk.Button(dialog, text = "Speichern", command = speichern).grid(row = 3, padx = 20, pady = 20)

        dialog.grab_set() #Interaktionen sind nur im Dialog-Fenster möglich, solange es offen ist

    def zeige_fehler(self, meldung: str, parent: tk.Misc | None = None) -> None:
        """Zeigt Fehler bei der Benutzung der Anwendung an
        
        Args:
            meldung: Fehler
            parent: übergeordnetes Element, in dem der Fehler angezeigt werden soll,
            falls None wird es innerhalb von root angezeigt
        """
        messagebox.showerror("Fehler", meldung, parent = parent if parent is not None else self.root)

    def zeige_hinweis(self) -> None:
        """Hinweisbox für Informationen zur Abweichung"""
        messagebox.showinfo(title = "Info zur Abweichung", message = "Zeigt die Differenz aus den bisher gesammelten ECTS zu den Soll-ECTS aus den vorherigen Semestern." \
        "Die Soll-ECTS des aktuellen Semestern werden dabei nicht berücksichtigt. Eine grüne Textfarbe bedeutet, dass mehr ECTS gesammelt wurden, als bisher verlangt." \
        "Eine rote Textfarbe bedeutet einen Rückstand.", parent = self.root)