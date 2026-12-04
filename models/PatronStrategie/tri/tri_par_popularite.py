from models.PatronComposite.composant import Composant
from models.PatronStrategie.tri.strategie_tri import StrategieTrie


class triParPopularite(StrategieTrie):
    def __init__(self):
        super().__init__()

    def trie(self, produits: list[Composant]) -> list[Composant]:
        produits.sort(key=lambda composant: composant.nb_ventes)
        return produits
