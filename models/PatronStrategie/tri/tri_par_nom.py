from models.PatronComposite.composant import Composant


from models.PatronStrategie.tri.strategie_tri import StrategieTri


class tri_par_nom(StrategieTri):
    def __init__(self):
        super().__init__()

    def tri(self,produits:list[Composant]) -> list[Composant]:
        produits = sorted(produits, key=lambda composant: composant.nom)
        return produits