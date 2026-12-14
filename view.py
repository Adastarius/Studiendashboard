import tkinter as tk
from tkinter import messagebox
from typing import Callable
import datetime

class View:

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Studiendashboard")
        self._erstelle_rahmen()

    def verbinde(self, on_buchen: Callable[[int, int], None], on_ergebnis_erfassen: Callable[[int, int, float, datetime.date, str], None]) -> None:
        self.on_buchen = on_buchen
        self.on_ergebnis_erfassen = on_ergebnis_erfassen

    def zeige_daten(self, daten: dict) -> None:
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
        self.kopfzeile_rahmen = tk.Frame(self.root)
        self.kopfzeile_rahmen.grid(row = 0)
        self.kennzahlen_rahmen = tk.Frame(self.root)
        self.kennzahlen_rahmen.grid(row = 1)
        self.module_rahmen = tk.Frame(self.root)
        self.module_rahmen.grid(row = 2, sticky="ew")
        self.root.columnconfigure(0, weight = 1)
    
    def _zeige_kopf(self, daten: dict) -> None:
        tk.Label(self.kopfzeile_rahmen, text = f"Hallo {daten['name']}", font = ("TkDefaultFont", 11, "bold")).grid(row = 0, column = 1)
        tk.Label(self.kopfzeile_rahmen, text = f"Matrikelnummer: {daten['matrikelnummer']}").grid(row = 1, column = 0, padx = 50, pady = 50)
        tk.Label(self.kopfzeile_rahmen, text = f"Studiengang: {daten['studiengang']}").grid(row = 1, column = 1, padx = 50, pady = 50)
        tk.Label(self.kopfzeile_rahmen, text = f"Aktuelles Semester: {daten['aktuelles_semester']}").grid(row = 1, column = 2, padx = 50, pady = 50)

    def _zeige_kennzahlen(self, daten: dict) -> None:
        tk.Label(self.kennzahlen_rahmen, text = f"Durchschnitt: {self._formatiere_durchschnitt(daten['durchschnitt'])}").grid(row = 0, column = 0, padx = 50, pady = 50)
        tk.Label(self.kennzahlen_rahmen, text = f"Gesammelte ECTS: {daten['gesammelte_ects']}/{daten['regelstudienzeit'] * 30}").grid(row = 0, column = 1, padx = (150, 50), pady = 50)
        tk.Label(self.kennzahlen_rahmen, text = f"Abweichung (zu Soll-ECTS aus vorherigen Semestern): {daten['abweichung']:+d}").grid(row = 0, column = 2, padx = 80, pady = 50)

    def _zeige_semester(self, daten: dict) -> None:
        zeile = 0
        for semester in daten['semester']:
            tk.Label(self.module_rahmen, text = f"{semester['nummer']}. Semester", font = ("TkDefaultFont", 11, "bold")).grid(row = zeile, column = 0)
            zeile += 1
            for modul in semester['module']:
                self._zeige_modul(self.module_rahmen, zeile, modul, daten['id'])
                zeile += 1

    def _zeige_modul(self, parent: tk.Frame, zeile: int, modul: dict, student_id: int) -> None:
        tk.Label(parent, text = modul['name']).grid(row = zeile, column = 0, padx = 20, pady = 20, sticky = "w")
        tk.Label(parent, text = f"ECTS: {modul['ects']}").grid(row = zeile, column = 1, padx = 20, pady = 20)
        tk.Label(parent, text = f"Status: {modul['status']}").grid(row = zeile, column = 2, padx = 20, pady = 20)
        if modul['status'] == "buchbar":
            tk.Button(parent, text = "Buchen", command = lambda mid = modul['id']: self.on_buchen(student_id, mid)).grid(row = zeile, column = 3)
        if modul['status'] == "in Bearbeitung":
            tk.Button(parent, text= "Ergebnis erfassen", command = lambda m = modul: self.oeffne_ergebnis_dialog(student_id, m)).grid(row = zeile, column = 3)
        if modul['status'] == "bestanden":
            tk.Label(parent, text = f"Note: {modul}")

    def _formatiere_durchschnitt(self, durchschnitt: float | None) -> str:
        if durchschnitt is None:
            return "-"
        return f"{durchschnitt:.2f}".replace(".", ",")
    
    def oeffne_ergebnis_dialog(self, student_id: int, modul: dict) -> None:
        dialog = tk.Toplevel(self.root)
        dialog.title("Ergebnis erfassen")
        dialog.transient(self.root)

        def speichern() -> None:
            try:
                note = float(note_input.get().strip().replace(",", "."))
                datum = datetime.date.fromisoformat(datum_input.get())
                art = variable.get()
            except ValueError as fehler:
                self.zeige_fehler(str(fehler), dialog)
                return
            self.on_ergebnis_erfassen(student_id, modul['id'], note, datum, art)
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

        dialog.grab_set()

    def zeige_fehler(self, meldung: str, parent: tk.Misc | None = None) -> None:
        messagebox.showerror("Fehler", meldung, parent = parent if parent is not None else self.root)