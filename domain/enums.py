from enum import Enum

class Abschluss(Enum):
    """Enthält die Abschlüsse der Studiengänge"""
    BACHELOR = 1
    MASTER = 2

class Pruefungsart(Enum):
    """Enthält die Prüfungsarten, welche in einem Modul verfügbar sind"""
    KLAUSUR = 1
    PRAESENTATION = 2
    PORTFOLIO = 3
    WORKBOOK = 4