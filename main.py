
from models import Produit, Client

from database.sqlite_dao import SQLiteDAO
from database.mysql_dao import MySQLDAO


def choisir_base():
    """Permet de choisir le système de stockage."""

    print("\n===================================")
    print("       BOUTIQUE NORIA")
    print("===================================")
    print("1. Utiliser SQLite")
    print("2. Utiliser MySQL")

    choix = input("Votre choix : ").strip()

    try:
        if choix == "1":
            print("\nBase sélectionnée : SQLite")
            return SQLiteDAO()

        elif choix == "2":
            print("\nBase sélectionnée : MySQL")
            return MySQLDAO()

        else:
            print("Choix invalide.")
            return None

    except Exception as erreur:
        print("Impossible d'initialiser la base :", erreur)
        return None


def afficher_menu():
    """Affiche les opérations disponibles."""

    print("\n========== MENU PRINCIPAL ==========")
    print("1. Ajouter un produit")
    print("2. Afficher les produits")
    print("3. Modifier le prix d'un produit")
    print("4. Ajouter un client")
    print("5. Afficher les clients")
    print("6. Rechercher un client par e-mail")
    print("0. Quitter")


def ajouter_produit(dao):
    """Récupère les informations et crée un produit."""

    print("\n--- Nouveau produit ---")

    nom = input("Nom du produit : ").strip()

    if not nom:
        print("Le nom ne peut pas être vide.")
        return

    try:
        prix = float(input("Prix en DH : "))

        if prix < 0:
            print("Le prix ne peut pas être négatif.")
            return

        article = Produit(None, nom, prix)
        dao.ajouter_produit(article)

    except ValueError:
        print("Veuillez saisir un prix numérique valide.")


def afficher_produits(dao):
    """Affiche tous les produits enregistrés."""

    print("\n--- Catalogue de la boutique ---")

    produits = dao.lister_produits()

    if not produits:
        print("Aucun produit enregistré.")
        return

    for produit in produits:
        print(produit)


def modifier_prix(dao):
    """Modifie le prix d'un produit existant."""

    print("\n--- Modification du prix ---")

    try:
        identifiant = int(input("Identifiant du produit : "))
        nouveau_prix = float(input("Nouveau prix en DH : "))

        if identifiant <= 0 or nouveau_prix < 0:
            print("Identifiant ou prix invalide.")
            return

        dao.modifier_prix_produit(identifiant, nouveau_prix)

    except ValueError:
        print("Veuillez saisir des valeurs numériques valides.")


def ajouter_client(dao):
    """Enregistre un nouveau client."""

    print("\n--- Nouveau client ---")

    nom = input("Nom du client : ").strip()
    email = input("Adresse e-mail : ").strip()

    if not nom or not email:
        print("Le nom et l'e-mail sont obligatoires.")
        return

    if "@" not in email or "." not in email:
        print("Veuillez saisir une adresse e-mail valide.")
        return

    personne = Client(None, nom, email)
    dao.ajouter_client(personne)


def afficher_clients(dao):
    """Affiche les clients enregistrés."""

    print("\n--- Liste des clients ---")

    clients = dao.lister_clients()

    if not clients:
        print("Aucun client enregistré.")
        return

    for client in clients:
        print(client)


def rechercher_client(dao):
    """Recherche un client à partir de son adresse e-mail."""

    print("\n--- Recherche d'un client ---")

    email = input("Adresse e-mail à rechercher : ").strip()

    if not email:
        print("L'adresse e-mail ne peut pas être vide.")
        return

    client = dao.rechercher_client_par_email(email)

    if client is None:
        print("Aucun client trouvé avec cette adresse.")
    else:
        print("Client trouvé :")
        print(client)


def lancer_application():
    """Fonction principale de l'application."""

    dao = choisir_base()

    if dao is None:
        print("L'application ne peut pas démarrer.")
        return

    while True:

        afficher_menu()

        choix = input("Choisissez une opération : ").strip()

        if choix == "1":
            ajouter_produit(dao)

        elif choix == "2":
            afficher_produits(dao)

        elif choix == "3":
            modifier_prix(dao)

        elif choix == "4":
            ajouter_client(dao)

        elif choix == "5":
            afficher_clients(dao)

        elif choix == "6":
            rechercher_client(dao)

        elif choix == "0":
            print("\nMerci d'avoir utilisé Boutique Noria.")
            break

        else:
            print("Choix invalide. Veuillez réessayer.")


if __name__ == "__main__":
    lancer_application()
