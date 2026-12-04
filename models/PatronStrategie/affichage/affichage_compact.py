from models.PatronComposite.composant import Composant
from models.PatronStrategie.affichage.strategie_affichage import Affichage


class AffichageCompact(Affichage):
    def __init__(self):
        super().__init__()

    def formater(self, produits: list[Composant]) -> list[dict]:
        resultat = []
        for produit in produits:
            donnees = {"id": produit.id,
                       "nom": produit.nom,
                       "prix_total": produit.prix,
                       "nb_ventes": produit.nb_ventes,
                       "image_url": produit.image_url}
            resultat.append(donnees)
        return resultat
