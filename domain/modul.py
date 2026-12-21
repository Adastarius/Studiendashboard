from domain.pruefungsleistung import Pruefungsleistung
from domain.enums import Pruefungsart

class Modul:
    """Klasse für ein Modul, welches von Studenten belegt werden kann.
    Enthält eine Methode zum Hinzufügen einer Prüfungsleistung. 'pruefungsleistungen'
    ist eine Liste, da es mehrere Prüfungsleistungen geben könnte bzw. Alternativen.
    """
    
    def __init__(self, id: int, name: str, ects: int, pruefungsart: Pruefungsart):
        """Erstellung eines Moduls, es wird eine leere Liste von Prüfungsleistungen erzeugt und
        anschließend eine Prüfungsleistung hinzugefügt, da ein Modul mindestens eine Prüfungsleistung braucht.
        """

        self._id = id
        self.name = name
        self.ects = ects
        self._pruefungsleistungen = []
        self.fuege_pruefungsleistung_hinzu(pruefungsart)

    def __eq__(self, other: object) -> bool:
        """Methode, um zwei Module zu vergleichen.
        
        Args:
            other: ein Modul, welches mit diesem verglichen werden soll
            
        Returns:
            einen Wahrheitswert, ob es sich um dasselbe Modul handelt.
            Wenn das übergebene Objekt kein Modul ist, wird zurückgegeben, dass ein Vergleich für
            diesen Fall nicht implementiert ist in dieser Klasse.
            Liefert True, wenn die IDs der Module übereinstimmen oder es sich um dasselbe Objekt
            im Speicher handelt (self is other, liefert True auch wenn noch keine ID vorliegt,
            also das Modul-Objekt noch nicht gespeichert wurde). Wenn keine ID vorliegt und es sich nicht
            um dasselbe Objekt handelt (im Fall davor geprüft), soll False zurückgegeben werden. 
            
        """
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
        """Gibt eine Kopie der Liste der Prüfungsleistungen zurück"""
        return list(self._pruefungsleistungen)

    def fuege_pruefungsleistung_hinzu(self, pruefungsart: Pruefungsart) -> None:
        """Methode, um eine Prüfungsleistung zum Modul hinzuzufügen
        
        Args:
            pruefungsart: Art der Prüfung als Enum
        
        Raises:
            TypeError: falls 'pruefungsart' kein Member der Enum Pruefungsart ist
        """

        if not isinstance(pruefungsart, Pruefungsart):
            raise TypeError("Der Typ der Prüfungsart ist ungültig.")
        pruefungsleistung = Pruefungsleistung(pruefungsart = pruefungsart)
        self._pruefungsleistungen.append(pruefungsleistung)