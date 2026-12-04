from flask import Flask, render_template, request
from catalogue import Catalogue
from models.PatronStrategie.affichage.affichage_detaille import AffichageDetaille
from models.PatronStrategie.tri.tri_par_popularite import triParPopularite
from models.PatronStrategie.tri.tri_par_prix import triParPrix
app = Flask(__name__)
catalogue = Catalogue("data/catalogue.json")


@app.route("/")
def index():

    tri = triParPrix() 
    affichage = AffichageDetaille()  

    # ===== AJOUTER DU CODE ICI POUR INSTANCIER VOS STRATÉGIES APRÈS LE REFACTORING =====

    produits = catalogue.afficher_produits(tri, affichage) # Ligne à ajuster après le refactoring

    return render_template(
        "catalogue.html",
        produits=produits,
        tri_actif=tri,
        affichage_actif=affichage,
    )


@app.route("/produit/<int:id>")
def detail(id: int):
    produit = catalogue.obtenir(id)
    if produit is None:
        return "Produit introuvable", 404

    return render_template("produit.html", produit=produit)


if __name__ == "__main__":
    app.run(debug=True)
