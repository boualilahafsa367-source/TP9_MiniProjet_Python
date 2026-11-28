
import sqlite3
from pathlib import Path

from models import Produit, Client


# Chemin de la base SQLite, située dans le dossier data
DOSSIER_DATA = Path(__file__).resolve().parent.parent / "data"
DOSSIER_DATA.mkdir(exist_ok=True)

CHEMIN_BASE = DOSSIER_DATA / "boutique_noria.db"


class SQLiteDAO:

    def __init__(self):
        # Création des tables dès l'initialisation du DAO
        self.creer_tables()

    def connecter(self):
        """Ouvre une connexion vers la base SQLite."""
        return sqlite3.connect(CHEMIN_BASE)

    def creer_tables(self):
        """Crée les tables si elles n'existent pas encore."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prix REAL NOT NULL CHECK(prix >= 0)
                )
            """)

            curseur.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)

            connexion.commit()

        finally:
            connexion.close()

    def ajouter_produit(self, produit):
        """Enregistre un nouveau produit."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )

            connexion.commit()

            print("Produit ajouté avec succès.")

        except sqlite3.Error as erreur:
            print("Erreur lors de l'ajout du produit :", erreur)

        finally:
            connexion.close()

    def ajouter_client(self, client):
        """Enregistre un nouveau client."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )

            connexion.commit()

            print("Client ajouté avec succès.")

        except sqlite3.Error as erreur:
            print("Erreur lors de l'ajout du client :", erreur)

        finally:
            connexion.close()

    def lister_produits(self):
        """Récupère tous les produits de la boutique."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute(
                "SELECT id, nom, prix FROM produits ORDER BY id"
            )

            lignes = curseur.fetchall()

            return [
                Produit(id, nom, prix)
                for id, nom, prix in lignes
            ]

        except sqlite3.Error as erreur:
            print("Erreur de lecture des produits :", erreur)
            return []

        finally:
            connexion.close()

    def lister_clients(self):
        """Récupère tous les clients enregistrés."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute(
                "SELECT id, nom, email FROM clients ORDER BY id"
            )

            lignes = curseur.fetchall()

            return [
                Client(id, nom, email)
                for id, nom, email in lignes
            ]

        except sqlite3.Error as erreur:
            print("Erreur de lecture des clients :", erreur)
            return []

        finally:
            connexion.close()

    def rechercher_client_par_email(self, email):
        """Recherche un client grâce à son adresse e-mail."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute(
                """
                SELECT id, nom, email
                FROM clients
                WHERE email = ?
                """,
                (email,)
            )

            ligne = curseur.fetchone()

            if ligne is None:
                return None

            return Client(*ligne)

        except sqlite3.Error as erreur:
            print("Erreur pendant la recherche :", erreur)
            return None

        finally:
            connexion.close()

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        """Modifie le prix d'un produit à partir de son identifiant."""

        connexion = self.connecter()

        try:
            curseur = connexion.cursor()

            curseur.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (nouveau_prix, id_produit)
            )

            connexion.commit()

            if curseur.rowcount > 0:
                print("Prix du produit modifié avec succès.")
                return True

            print("Aucun produit ne correspond à cet identifiant.")
            return False

        except sqlite3.Error as erreur:
            print("Erreur lors de la modification :", erreur)
            return False

        finally:
            connexion.close()
