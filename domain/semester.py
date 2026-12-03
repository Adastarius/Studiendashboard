from domain.modul import Modul

class Semester:
    def __init__(self, nummer: int):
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
        return list(self._module)

    def fuege_modul_hinzu(self, modul: Modul) -> None:
        if not isinstance(modul, Modul):
            raise TypeError("Der Typ des Moduls ist ungültig.")
        if modul in self._module:
            raise ValueError("Das Modul ist bereits vorhanden.")
        self._module.append(modul)