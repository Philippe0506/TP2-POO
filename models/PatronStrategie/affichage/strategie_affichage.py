from abc import ABC, abstractmethod

from models.PatronComposite.composant import Composant


class Affichage(ABC):
    def __init__(self):
        pass
    @abstractmethod
    def formater(self,produits:list[Composant]) -> list[dict]:
        pass