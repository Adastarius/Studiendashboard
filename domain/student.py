import datetime
from domain.modul import Modul
from domain.belegung import Belegung
from domain.studiengang import Studiengang

class Student:
    def __init__(self, id: int, name: str, matrikelnummer: str, studienbeginn: datetime.date, studiengang: Studiengang):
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
            raise ValueError("Die matrikelnummer muss angegeben werden.")
        self._matrikelnummer = str(value).strip()

    @property
    def studienbeginn(self) -> datetime.date:
        return self._studienbeginn

    @property
    def belegungen(self) -> list[Belegung]:
        return list(self._belegungen)

    @property
    def abgeschlossene_module(self) -> list[Modul]:
        return [belegung.modul for belegung in self._belegungen if belegung.ist_bestanden]

    @property
    def studiengang(self) -> Studiengang:
        return self._studiengang

    def bestimme_semester(self, heute: datetime.date) -> int:
        dauer = heute - self._studienbeginn
        if dauer.days < 0:
            raise ValueError("Das heutige Datum liegt vor dem Studienbeginn.")
        
        dauer_in_monaten = (heute.year - self._studienbeginn.year) * 12 + (heute.month - self._studienbeginn.month)
        semester = int(dauer_in_monaten / 6) + 1
        return semester

    def buche_modul(self, modul: Modul, heute: datetime.date) -> Belegung:
        for belegung in self._belegungen:
            if belegung.modul == modul and belegung.ist_bestanden:
                raise ValueError("Das Modul wurde bereits bestanden.")
            if belegung.ist_aktuell(heute) and belegung.modul == modul:
                raise ValueError("Es existiert eine aktuelle Belegung für das Modul.")
            
        belegung = Belegung(heute, modul)
        self._belegungen.append(belegung)
        return belegung