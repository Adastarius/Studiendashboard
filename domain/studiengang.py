from domain.enums import Abschluss
from domain.semester import Semester

class Studiengang:
    """Klasse für einen Studiengang, verfügt über eine Methode, um Semester hinzuzufügen"""

    def __init__(self, name: str, abschluss: Abschluss, regelstudienzeit: int):
        """Erstellung eines Studiengangs, eine leere Liste für Semester-Objekte wird erstellt
        
        Args:
            name: Name des Studiengangs
            abschluss: der Abschluss als Member der Enum Abschluss
            regelstudienzeit: Regelstudienzeit (Anzahl der Semester)
        """

        self.name = name
        self.abschluss = abschluss
        self.regelstudienzeit = regelstudienzeit
        self._semester = []

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("Der Typ des Namens ist ungültig.")
        if str(value).strip() == "":
            raise ValueError("Der Name fehlt.")
        self._name = str(value).strip()

    @property
    def abschluss(self) -> Abschluss:
        return self._abschluss

    @abschluss.setter
    def abschluss(self, value: Abschluss) -> None:
        """Setter-Methode des Abschlusses
        
        Args:
            value: der Abschluss als Member der Enum Abschluss
            
        Raises:
            TypeError: falls 'value' kein Abschluss ist
        """
        
        if not isinstance(value, Abschluss):
            raise TypeError("Der Typ des Abschlusses ist ungültig.")
        self._abschluss = value

    @property
    def regelstudienzeit(self) -> int:
        return self._regelstudienzeit

    @regelstudienzeit.setter
    def regelstudienzeit(self, value: int) -> None:
        """Setter-Methode für die Regelstudienzeit
        
        Args:
            value: Regelstudienzeit als Anzahl der Semester
        
        Raises:
            TypeError: falls 'value' kein Integer ist
            ValueError: falls 'value' kleiner als 1 ist
        """
        if not isinstance(value, int):
            raise TypeError("Der Typ der Regelstudienzeit ist ungültig.")
        if value < 1:
            raise ValueError("Die Regelstudienzeit muss mindestens ein Semester betragen.")
        self._regelstudienzeit = value

    @property
    def semester(self) -> list[Semester]:
        """Gibt eine Kopie der Liste der Semester zurück"""
        return list(self._semester)

    def fuege_semester_hinzu(self, semester: Semester) -> None:
        """Hinzufügen eines Semesters zum Studiengang
        
        Args:
            semester: Semester, welches hinzugefügt werden soll
            
        Raises:
            TypeError: falls 'semester' kein Semester ist
            ValueError: falls das Semester bereits im Studiengang enthalten ist
            oder es schon ein Semester mit derselben Nummer im Studiengang gibt
        """
        
        if not isinstance(semester, Semester):
            raise TypeError("Der Typ des Semesters ist ungültig.")
        if semester in self._semester:
            raise ValueError("Das Semester ist bereits im Studiengang enthalten.")
        if any(semester.nummer == s.nummer for s in self._semester):
            raise ValueError("Ein Semester mit der Nummer des übergebenen Semester-Objekts ist bereits vorhanden.")
        self._semester.append(semester) 