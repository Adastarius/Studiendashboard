from repository import Repository
from service import Service
from view import View
from controller import Controller
import tkinter as tk
from testdaten import Testdaten

class Application:
    """Klasse zur Verdrahtung von Controller, View, Repository und Service,
     ruft Methode zur Erstellung von Testdaten auf, Programmeinstieg"""

    def __init__(self):
        """Erstellung der Programmkomponenten und Verdrahtung"""
        self.repository = Repository("database.db")
        self.service = Service()
        self.root = tk.Tk()
        self.view = View(self.root)
        self.controller = Controller(self.repository, self.service, self.view)
        self.testdaten = Testdaten(self.repository)

        self.view.verbinde(self.controller.belege_modul, self.controller.erfasse_ergebnis)

    def lade_dashboard(self) -> None:
        """Laden und Anzeigen der Daten für das Dashboard"""
        self.controller.lade_dashboard_daten(1)
        self.view.root.mainloop()
        
if __name__ == "__main__":
    app = Application()
    app.testdaten.erzeuge_testdaten()
    app.lade_dashboard()


