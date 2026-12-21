import datetime
from domain.ergebnis import Ergebnis
from domain.modul import Modul
from domain.enums import Pruefungsart

FRIST_TAGE = 365 #Tage zum Abschließen eines Moduls

class Belegung: 
    """Klasse für die Belegung eines Moduls durch einen Studenten

    Enthält eine Liste von Ergebnissen, eine Methode zum Hinzufügen eines neuen Ergebnisses
    und eine Methode zur Prüfung, ob die Belegung in dem Modul aktuell ist.
    """

    def __init__(self, belegt_am: datetime.date, modul: Modul) -> None:
        """Erstellung einer Belegung
        
        Args:
            belegt_am: Datum der Belegung des Moduls
            modul: das Modul, welches belegt wird

        Raises:
            TypeError: wenn 'belegt_am' kein Datum oder 'modul' kein Modul ist
        """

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
        """Gibt eine Kopie der Liste der Ergebnisse zurück"""
        return list(self._ergebnisse)

    @property
    def modul(self) -> Modul:
        return self._modul

    @property
    def ist_bestanden(self) -> bool:
        """Gibt einen Warhrheitswert zurück, ob ein bestandenes Ergebnis in der Liste
        der Ergebnisse vorliegt"""
        return any(ergebnis.bestanden for ergebnis in self._ergebnisse)

    def fuege_ergebnis_hinzu(self, note: float, pruefungsdatum: datetime.date, pruefungsart: Pruefungsart) -> Ergebnis:
        """Methode, um ein Ergebnis zur Belegung hinzuzufügen. Die Versuchsnummer wird dabei
        anhand der Länge der Liste der Ergebnisse hochgezählt und nicht manuell als Parameter übergeben, um
        doppelte Versuchsnummern zu vermeiden.
        
        Returns:
            ein Ergebnis-Objekt für die Speicherung in der Datenbank
            
        Raises:
            ValueError: falls schon ein bestandenes Ergebnis in der Belegung vorliegt,
            falls die Frist zum Abschließen des Moduls vergangen ist, falls die Prüfungsart
            nicht in den Prüfungsarten des Moduls vorhanden ist oder falls das Prüfungsdatum vor dem Belegungsdatum liegt
        """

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
        """Prüft, ob die Belegung aktuell ist
        
        Args:
            datum: ein Datum, zum dem die Aktualität geprüft werden soll

        Returns:
            einen Wahrheitswert, ob die Dauer der Belegung in Tagen unter der Frist liegt und
            die Belegung noch nicht bestanden ist"""
        
        dauer = datum - self.belegt_am
        dauer_in_tagen = dauer.days
        return dauer_in_tagen < FRIST_TAGE and not self.ist_bestanden