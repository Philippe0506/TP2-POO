from models.PatronComposite.composant import Composant


from models.PatronStrategie.tri.strategie_tri import StrategieTri


class tri_par_nom(StrategieTri):
    def __init__(self,nom: str):
        self.nom = nom
        super().__init__()

    def tri(self,produits:list[Composant]) -> list[Composant]:
        filtre = list[Composant]()
        for composant in produits:
            if composant.nom == self.nom:
                filtre.append(composant)
            else: continue
        return filtre