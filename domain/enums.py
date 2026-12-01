from enum import Enum

class Abschluss(Enum):
    BACHELOR = 1
    MASTER = 2

class Pruefungsart(Enum):
    KLAUSUR = 1
    PRAESENTATION = 2
    PORTFOLIO = 3
    WORKBOOK = 4