from domain.modul import Modul

class Semester:
    """Klasse für die Semester eines Studiengangs. Enthält eine Methode zum Hinzufügen
    von Modulen. Jedes Semester gehört zu genau einem Studiengang und enthält eine Liste von Modulen.
    """
    def __init__(self, nummer: int):
        """Erstellen eines Semesters
        
        Args:
            nummer: Nummer des Semesters im Studiengang
        """
        
        self.nummer = nummer
        self._module = []

    @property
    def nummer(self) -> int:
        return self._nummer

    @nummer.setter
    def nummer(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("Der Typ der Nummer ist ungültig.")
        if value > 0:
            self._nummer = value
        else:
            raise ValueError("Nummer des Semesters muss größer als 0 sein.")

    @property
    def module(self) -> list[Modul]:
        """Gibt eine Kopie der Liste der Module eines Semesters zurück"""
        return list(self._module)

    def fuege_modul_hinzu(self, modul: Modul) -> None:
        """Fügt ein Modul zum Semester hinzu
        
        Args:
            modul: Modul-Objekt, welches hinzugefügt werden soll
            
        Raises:
            TypeError: falls 'modul' kein Modul ist
            ValueError: falls das Modul bereits im Semester enthalten ist
        """
        
        if not isinstance(modul, Modul):
            raise TypeError("Der Typ des Moduls ist ungültig.")
        if modul in self._module:
            raise ValueError("Das Modul ist bereits vorhanden.")
        self._module.append(modul)