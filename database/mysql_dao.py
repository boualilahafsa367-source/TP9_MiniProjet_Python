
import mysql.connector
from mysql.connector import Error

from models import Produit, Client


# Informations de connexion à adapter à ton serveur MySQL
CONFIG_MYSQL = {
    "host": "localhost",
    "user": "root",
    "password": "hafsabou2006!",
    "database": "boutique_noria"
}


class MySQLDAO:

    def __init__(self):
        # La base et les tables sont préparées au démarrage
        self.creer_tables()

    def connecter(self, avec_base=True):
        """Établit une connexion au serveur MySQL."""

        configuration = CONFIG_MYSQL.copy()

        # Permet de se connecter au serveur sans sélectionner
        # une base qui n'a pas encore été créée.
        if not avec_base:
            configuration.pop("database")

        return mysql.connector.connect(**configuration)

    def creer_tables(self):
        """Crée la base de données et ses deux tables."""

        connexion = None
        curseur = None

        try:
            # Première connexion : au serveur uniquement
            connexion = self.connecter(avec_base=False)
            curseur = connexion.cursor()

            curseur.execute(
                "CREATE DATABASE IF NOT EXISTS boutique_noria"
            )

            curseur.close()
            connexion.close()

            # Deuxième connexion : à la base nouvellement créée
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(150) NOT NULL,
                    prix DECIMAL(10, 2) NOT NULL
                )
            """)

            curseur.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(150) NOT NULL,
                    email VARCHAR(180) NOT NULL UNIQUE
                )
            """)

            connexion.commit()

        except Error as erreur:
            print("Erreur de création de la base MySQL :", erreur)

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()

    def ajouter_produit(self, produit):
        """Ajoute un produit dans la base MySQL."""

        connexion = None
        curseur = None

        try:
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute(
                "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )

            connexion.commit()
            print("Produit ajouté avec succès.")

        except Error as erreur:
            print("Erreur lors de l'ajout du produit :", erreur)

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()

    def ajouter_client(self, client):
        """Ajoute un client dans la base MySQL."""

        connexion = None
        curseur = None

        try:
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute(
                "INSERT INTO clients (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )

            connexion.commit()
            print("Client ajouté avec succès.")

        except Error as erreur:
            print("Erreur lors de l'ajout du client :", erreur)

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()

    def lister_produits(self):
        """Retourne la liste des produits MySQL."""

        connexion = None
        curseur = None

        try:
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute(
                "SELECT id, nom, prix FROM produits ORDER BY id"
            )

            lignes = curseur.fetchall()

            return [
                Produit(id, nom, float(prix))
                for id, nom, prix in lignes
            ]

        except Error as erreur:
            print("Erreur de lecture des produits :", erreur)
            return []

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()

    def lister_clients(self):
        """Retourne la liste des clients MySQL."""

        connexion = None
        curseur = None

        try:
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute(
                "SELECT id, nom, email FROM clients ORDER BY id"
            )

            lignes = curseur.fetchall()

            return [
                Client(id, nom, email)
                for id, nom, email in lignes
            ]

        except Error as erreur:
            print("Erreur de lecture des clients :", erreur)
            return []

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()

    def rechercher_client_par_email(self, email):
        """Recherche un client MySQL avec son adresse e-mail."""

        connexion = None
        curseur = None

        try:
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute(
                """
                SELECT id, nom, email
                FROM clients
                WHERE email = %s
                """,
                (email,)
            )

            ligne = curseur.fetchone()

            if ligne is None:
                return None

            return Client(*ligne)

        except Error as erreur:
            print("Erreur pendant la recherche :", erreur)
            return None

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()

    def modifier_prix_produit(self, id_produit, nouveau_prix):
        """Modifie le prix d'un produit MySQL."""

        connexion = None
        curseur = None

        try:
            connexion = self.connecter()
            curseur = connexion.cursor()

            curseur.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (nouveau_prix, id_produit)
            )

            connexion.commit()

            if curseur.rowcount > 0:
                print("Prix du produit modifié avec succès.")
                return True

            print("Aucun produit ne correspond à cet identifiant.")
            return False

        except Error as erreur:
            print("Erreur lors de la modification :", erreur)
            return False

        finally:
            if curseur is not None:
                curseur.close()

            if connexion is not None and connexion.is_connected():
                connexion.close()
