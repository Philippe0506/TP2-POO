from abc import ABC, abstractmethod

from models.PatronComposite.composant import Composant


class StrategieTri(ABC):
    def __init__(self):
        pass
    @abstractmethod
    def tri(self,produits:list[Composant]) -> list[Composant]:
        pass