class Ergebnis:
    def __init__(self, note: float, versuch: int):
        self.note = note
        self.versuch = versuch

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
        return self.note <= 4.0

e = Ergebnis(3.5, 2)
e2 = Ergebnis(4.2, 1)
print(e.bestanden)
print(e2.bestanden)