from domain.enums import Abschluss
from domain.semester import Semester

class Studiengang:
    def __init__(self, name: str, abschluss: Abschluss, regelstudienzeit: int):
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
        if not isinstance(value, Abschluss):
            raise TypeError("Der Typ des Abschlusses ist ungültig.")
        self._abschluss = value

    @property
    def regelstudienzeit(self) -> int:
        return self._regelstudienzeit

    @regelstudienzeit.setter
    def regelstudienzeit(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("Der Typ der Regelstudienzeit ist ungültig.")
        if value < 1:
            raise ValueError("Die Regelstudienzeit muss mindestens ein Semester betragen.")
        self._regelstudienzeit = value

    @property
    def semester(self) -> list[Semester]:
        return list(self._semester)

    def fuege_semester_hinzu(self, semester: Semester) -> None:
        if not isinstance(semester, Semester):
            raise TypeError("Der Typ des Semesters ist ungültig.")
        if semester in self._semester:
            raise ValueError("Das Semester ist bereits im Studiengang enthalten.")
        if any(semester.nummer == s.nummer for s in self._semester):
            raise ValueError("Ein Semester mit der Nummer des übergebenen Semester-Objekts ist bereits vorhanden.")
        self._semester.append(semester) 