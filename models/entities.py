
# =====================================================
# Classe Produit : représente un article de la boutique
# =====================================================

class Produit:

    def __init__(self, id, nom, prix):
        self.id = id
        self.nom = nom
        self.prix = prix

    def __str__(self):
        return (
            f"Produit n°{self.id} | "
            f"{self.nom} | "
            f"Prix : {self.prix:.2f} DH"
        )


# =====================================================
# Classe Client : représente un client de la boutique
# =====================================================

class Client:

    def __init__(self, id, nom, email):
        self.id = id
        self.nom = nom
        self.email = email

    def __str__(self):
        return (
            f"Client n°{self.id} | "
            f"{self.nom} | "
            f"E-mail : {self.email}"
        )
