import datetime
from domain.ergebnis import Ergebnis
from domain.modul import Modul
from domain.enums import Pruefungsart

FRIST_TAGE = 365
class Belegung: 
    def __init__(self, belegt_am: datetime.date, modul: Modul):
        if isinstance(belegt_am, datetime.date):
            self._belegt_am = belegt_am
        else:
            raise TypeError("Der Typ des Datums ist ungültig (Jahr, Monat, Tag).")
        
        self._ergebnisse = []

        if isinstance(modul, Modul):
            self._modul = modul
        else:
            raise TypeError("Der Typ des Moduls ist ungültig.")

    @property
    def belegt_am(self) -> datetime.date:
        return self._belegt_am

    @property
    def ergebnisse(self) -> list[Ergebnis]:
        return list(self._ergebnisse)

    @property
    def modul(self) -> Modul:
        return self._modul

    @property
    def ist_bestanden(self) -> bool:
        return any(ergebnis.bestanden for ergebnis in self._ergebnisse)

    def fuege_ergebnis_hinzu(self, note: float, pruefungsdatum: datetime.date, pruefungsart: Pruefungsart) -> Ergebnis:
        if self.ist_bestanden:
            raise ValueError("Es liegt schon eine bestandene Prüfung vor.")
        elif not self.ist_aktuell(pruefungsdatum):
            raise ValueError(f"Seit Beginn der Belegung ist die Frist von {FRIST_TAGE} Tagen vergangen.")
        elif not any(pruefungsart == pruefungsleistung.pruefungsart for pruefungsleistung in self.modul.pruefungsleistungen):
            raise ValueError("Die Prüfungsart wurde nicht in den Prüfungsleistungen des Moduls gefunden.")
        elif pruefungsdatum < self.belegt_am:
            raise ValueError("Das Prüfungsdatum kann nicht vor dem Belegungsdatum des Moduls liegen.")
        else:
            versuch = len(self._ergebnisse) + 1
            ergebnis = Ergebnis(float(note), versuch, pruefungsart, pruefungsdatum)
            self._ergebnisse.append(ergebnis)
            return ergebnis
            
    def ist_aktuell(self, datum: datetime.date) -> bool:
        dauer = datum - self.belegt_am
        dauer_in_tagen = dauer.days
        return dauer_in_tagen < FRIST_TAGE and not self.ist_bestanden