from domain.enums import Pruefungsart
import datetime

class Ergebnis:
    def __init__(self, note: float, versuch: int, pruefungsart: Pruefungsart, pruefungsdatum: datetime.date):
        self.note = note
        self.versuch = versuch
        if not isinstance(pruefungsart, Pruefungsart):
            raise TypeError("Der Typ der Prüfungsart ist ungültig.")
        self._pruefungsart = pruefungsart
        if not isinstance(pruefungsdatum, datetime.date):
            raise TypeError("Der Typ des Datums ist ungültig (Jahr-Monat-Tag).")
        self._pruefungsdatum = pruefungsdatum

    @property
    def note(self) -> float:
        return self._note

    @note.setter
    def note(self, value: float) -> None:
        if value <= 5.0 and value >= 1.0:
            self._note = float(value)
        else:
            raise ValueError("Note muss zwischen 1.0 und 5.0 liegen")

    @property
    def versuch(self) -> int:
        return self._versuch

    @versuch.setter
    def versuch(self, value: int) -> None:
        if value >= 1:
            self._versuch = int(value)
        else:
            raise ValueError("Die Nummer des Versuchs muss mindestens 1 sein")

    @property
    def bestanden(self) -> bool:
        return self.note <= 4

    @property
    def pruefungsart(self) -> Pruefungsart:
        return self._pruefungsart

    @property
    def pruefungsdatum(self) -> datetime.date:
        return self._pruefungsdatum