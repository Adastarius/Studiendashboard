from typing import List

class Studiengang:
    def __init__(self, name: String, abschluss: Abschluss, regelstudienzeit: int, semester: list[Semester]):
        self.name = name
        self.abschluss = abschluss
        self.regelstudienzeit = regelstudienzeit
        self.semester = semester

    def fuege_semester_hinzu(self, semester: Semester):
        self.semester.append(semester) 