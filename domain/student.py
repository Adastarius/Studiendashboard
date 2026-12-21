import datetime
from domain.modul import Modul
from domain.belegung import Belegung
from domain.studiengang import Studiengang

class Student:
    """Klasse für Studierende. Verfügt über eine Methode zur Bestimmung des akutellen Semesters, zur Buchung eines Moduls
    und zur Rückgabe der abgeschlossenen Module als Liste."""

    def __init__(self, id: int, name: str, matrikelnummer: str, studienbeginn: datetime.date, studiengang: Studiengang):
        """Erstellung eines Studenten-Objekts. Es wird eine leere Liste der Belegungen erstellt.
        
        Args:
            id: Zur eindeutigen Identifikation eines Studenten, wird als Primärschlüssel in der Datenbank verwendet
            name: vollständiger Name des Studenten
            matrikelnummer: Matrikelnummer des Studenten
            studienbeginn: Datum des Studienbeginns (JJJJ-MM-TT)
            studiengang: Studiengang, in dem der/die Studierende eingeschrieben ist
            
        Raises:
            TypeError: falls 'studienbeginn' kein Datum ist oder 'studiengang' kein Studiengang
        """
        
        self._id = id
        self.name = name
        self.matrikelnummer = matrikelnummer
        if isinstance(studienbeginn, datetime.date):
            self._studienbeginn = studienbeginn
        else:
            raise TypeError("Der Typ des Datums ist ungültig (Jahr, Monat, Tag).")
        self._belegungen = []
        if isinstance(studiengang, Studiengang):
            self._studiengang = studiengang
        else:
            raise TypeError("Der Typ des Studiengangs ist ungültig.")

    @property
    def id(self) -> int:
        return self._id
    
    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if str(value).strip() == "":
            raise ValueError("Der Name muss angegeben werden.")
        self._name = str(value).strip()

    @property
    def matrikelnummer(self) -> str:
        return self._matrikelnummer

    @matrikelnummer.setter
    def matrikelnummer(self, value: str) -> None:
        if str(value).strip() == "":
            raise ValueError("Die Matrikelnummer muss angegeben werden.")
        self._matrikelnummer = str(value).strip()

    @property
    def studienbeginn(self) -> datetime.date:
        return self._studienbeginn

    @property
    def belegungen(self) -> list[Belegung]:
        """Gibt eine Kopie der Belegungen als Liste zurück"""
        return list(self._belegungen)

    @property
    def abgeschlossene_module(self) -> list[Modul]:
        """Gibt eine Liste der abgeschlossenen Module zurück"""
        return [belegung.modul for belegung in self._belegungen if belegung.ist_bestanden]

    @property
    def studiengang(self) -> Studiengang:
        return self._studiengang

    def bestimme_semester(self, heute: datetime.date) -> int:
        """Bestimmung des aktuellen Semesters anhand des übergebenens Datums
        
        Args:
            heute: das heutige Datum (JJJJ-MM-TT)
            
        Returns:
            das aktuelle Semester als Integer
            
        Raises:
            ValueError: falls das Datum vor dem Studienbeginn liegt
        """
        
        dauer = heute - self._studienbeginn
        if dauer.days < 0:
            raise ValueError("Das heutige Datum liegt vor dem Studienbeginn.")
        
        dauer_in_monaten = (heute.year - self._studienbeginn.year) * 12 + (heute.month - self._studienbeginn.month)
        semester = int(dauer_in_monaten / 6) + 1
        return semester

    def buche_modul(self, modul: Modul, datum: datetime.date) -> Belegung:
        """Buchung eines Moduls
        
        Args:
            modul: Modul, welches gebucht werden soll
            heute: heutiges Datum
            
        Returns:
            ein Belegung-Objekt
            
        Raises:
            ValueError: falls das Modul bereits bestanden ist, eine aktuelle Belegung für das Modul existiert oder das Belegungsdatum
            vor dem Studienbeginn liegt
        """
        if datum < self.studienbeginn:
            raise ValueError("Das Datum der Belegung liegt vor dem Studienbeginn")
        for belegung in self._belegungen:
            if belegung.modul == modul and belegung.ist_bestanden:
                raise ValueError("Das Modul wurde bereits bestanden.")
            if belegung.ist_aktuell(datum) and belegung.modul == modul:
                raise ValueError("Es existiert eine aktuelle Belegung für das Modul.")
            
        belegung = Belegung(datum, modul)
        self._belegungen.append(belegung)
        return belegung