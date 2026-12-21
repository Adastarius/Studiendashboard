from domain.enums import Pruefungsart

class Pruefungsleistung:
    """Klasse für die Prüfungsleistung eines Moduls"""

    def __init__(self, pruefungsart: Pruefungsart):
        """Erstellen einer Prüfungsleistung
        
        Args:
            pruefungsart: Member der Enum Pruefungsart
        """
        
        self.pruefungsart = pruefungsart

    @property
    def pruefungsart(self) -> Pruefungsart:
        return self._pruefungsart

    @pruefungsart.setter
    def pruefungsart(self, value: Pruefungsart) -> None:
        if isinstance(value, Pruefungsart):
            self._pruefungsart = value
        else:
            raise TypeError("Die Prüfungsart ist ungültig")