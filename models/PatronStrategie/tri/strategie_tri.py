from abc import ABC, abstractmethod

from models.PatronComposite.composant import Composant


class StrategieTrie(ABC):
    def __init__(self):
        pass
    @abstractmethod
    def trie(self,produits:list[Composant]) -> list[Composant]:
        pass