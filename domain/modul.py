from domain.pruefungsleistung import Pruefungsleistung
from domain.enums import Pruefungsart

class Modul:
    def __init__(self, id: int, name: str, ects: int, pruefungsart: Pruefungsart):
        self._id = id
        self.name = name
        self.ects = ects
        self._pruefungsleistungen = []
        self.fuege_pruefungsleistung_hinzu(pruefungsart)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Modul):
            return NotImplemented
        elif self is other:
            return True
        elif self.id is None or other.id is None:
            return False
        return self.id == other.id
        
    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        name = str(value).strip()
        if name == "":
            raise ValueError("Name muss angegeben werden")
        self._name = name

    @property
    def ects(self) -> int:
        return self._ects

    @ects.setter
    def ects(self, value: int) -> None:
        if value <= 0:
            raise ValueError("ECTS müssen über 0 sein")
        self._ects = int(value)

    @property
    def pruefungsleistungen(self) -> list[Pruefungsleistung]:
        return list(self._pruefungsleistungen)

    def fuege_pruefungsleistung_hinzu(self, pruefungsart: Pruefungsart) -> None:
        if not isinstance(pruefungsart, Pruefungsart):
            raise TypeError("Der Typ der Prüfungsart ist ungültig.")
        pruefungsleistung = Pruefungsleistung(pruefungsart = pruefungsart)
        self._pruefungsleistungen.append(pruefungsleistung)