from repository import Repository
from service import Service
from view import View
from controller import Controller
import tkinter as tk
from testdata import Testdata

class Application:
    
    def __init__(self):
        self.repository = Repository("database.db")
        self.service = Service()
        self.root = tk.Tk()
        self.view = View(self.root)
        self.controller = Controller(self.repository, self.service, self.view)
        self.testdata = Testdata(self.repository)

        self.view.verbinde(self.controller.belege_modul, self.controller.erfasse_ergebnis)

    def lade_dashboard(self) -> None:
        self.controller.lade_dashboard_daten(1)
        self.view.root.mainloop()
        
if __name__ == "__main__":
    app = Application()
    app.testdata.erzeuge_testdaten()
    app.lade_dashboard()


