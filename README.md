# TP9 – Mini-projet : Boutique Noria

## 1. Introduction

Dans ce mini-projet, nous avons développé une application personnalisée appelée **Boutique Noria**, destinée à la gestion des produits et des clients d'une boutique.

L'objectif est de créer une application permettant d'effectuer les principales opérations de gestion : ajouter des produits, consulter les produits enregistrés, modifier leurs prix, ajouter des clients, afficher leurs informations et rechercher un client à partir de son adresse e-mail.

Pour réaliser cette application, nous avons utilisé la programmation orientée objet en Python et intégré deux systèmes de gestion de bases de données : SQLite et MySQL.

Le projet permet ainsi d'utiliser la même application avec deux solutions de stockage différentes. Les fonctionnalités restent identiques, seul le système utilisé pour enregistrer et récupérer les données change.

## 2. Structure du projet et organisation du code

Afin de rendre le projet clair et facile à maintenir, nous avons organisé le code en plusieurs dossiers. Chaque dossier possède une responsabilité précise.

### 2.1. Dossier `models`

Ce dossier contient les classes qui représentent les éléments principaux de notre boutique.

**Fichier `entities.py`**

Il contient deux classes :

- `Produit` : représente un produit avec son identifiant, son nom et son prix.
- `Client` : représente un client avec son identifiant, son nom et son adresse e-mail.

Ces classes permettent de créer des objets à partir des informations saisies et de représenter les données manipulées par l'application.

**Fichier `__init__.py`**

Il permet d'exposer les classes `Produit` et `Client` afin de faciliter leur importation dans les autres fichiers du projet.

### 2.2. Dossier `database`

Ce dossier regroupe les classes responsables de la communication avec les bases de données.

**Fichier `sqlite_dao.py`**

Il contient la classe `SQLiteDAO`, qui assure toutes les opérations nécessaires avec SQLite.

Son rôle est notamment de :

- Établir la connexion avec le fichier de base de données.
- Créer les tables `produits` et `clients`.
- Ajouter des produits et des clients.
- Afficher les informations enregistrées.
- Rechercher un client par son e-mail.
- Modifier le prix d'un produit.

Les opérations SQL sont exécutées à l'aide du module `sqlite3`.

**Fichier `mysql_dao.py`**

Il contient la classe `MySQLDAO`, qui propose les mêmes opérations que `SQLiteDAO`, mais avec MySQL.

La connexion est réalisée à l'aide de `mysql.connector`. Ce fichier prend également en charge la création de la base de données et des tables nécessaires.

Les deux classes DAO possèdent donc les mêmes responsabilités fonctionnelles, mais utilisent des mécanismes de connexion et des requêtes adaptés à chaque système.

**Fichier `__init__.py`**

Il permet de définir le dossier `database` comme un package Python.

### 2.3. Dossier `data`

Ce dossier contient le fichier `boutique_noria.db`, qui représente la base de données SQLite.

Les informations enregistrées dans cette base sont conservées dans ce fichier, même après la fermeture de l'application.

MySQL, de son côté, conserve ses données dans sa propre base hébergée par le serveur.

### 2.4. Fichier principal `main.py`

Ce fichier représente le point d'entrée de notre application.

Il assure la communication entre l'utilisateur et les différentes classes du projet.

Il contient notamment :

- Le menu principal permettant de choisir entre SQLite et MySQL.
- Les fonctions d'ajout et d'affichage des produits.
- La fonction de modification du prix d'un produit.
- Les fonctions d'ajout et d'affichage des clients.
- La fonction de recherche d'un client par e-mail.
- La boucle principale qui permet de continuer à utiliser l'application jusqu'à ce que l'utilisateur décide de quitter.

Selon le choix effectué dans le menu, le programme utilise la classe `SQLiteDAO` ou `MySQLDAO`.

### 2.5. Autres fichiers

- `requirements.txt` : contient la bibliothèque `mysql-connector-python`, nécessaire à la connexion avec MySQL.


### Structure générale

```text
TP9-Python/
│
├── models/
│   ├── __init__.py
│   └── entities.py
│
├── database/
│   ├── __init__.py
│   ├── sqlite_dao.py
│   └── mysql_dao.py
│
├── data/
│   └── boutique_noria.db
│
│
│
│
├── main.py
└── requirements.txt
```



## 3. Exécution et résultats

L'application propose deux possibilités d'exécution. Dans les deux cas, les fonctionnalités sont les mêmes. La différence concerne uniquement la base de données utilisée.

### 3.1. Premier cas : utilisation de SQLite

<img width="1920" height="1080" alt="Screenshot (1455)" src="https://github.com/user-attachments/assets/84b90958-8c92-49b7-99e3-e108b4a9b82c" />
<img width="1920" height="1080" alt="Screenshot (1456)" src="https://github.com/user-attachments/assets/88871d42-fbb1-43d9-b4c3-c6fee1d27dad" />
<img width="1920" height="1080" alt="Screenshot (1457)" src="https://github.com/user-attachments/assets/b02ed084-ca9c-433b-8c07-df217c56230b" />
<img width="1920" height="1080" alt="Screenshot (1458)" src="https://github.com/user-attachments/assets/caeeba38-d29c-4c99-9966-d9c4c518537e" />
<img width="1920" height="1080" alt="Screenshot (1459)" src="https://github.com/user-attachments/assets/6a2be2fb-3cee-4128-a27b-80966f338bbf" />
<img width="1920" height="1080" alt="Screenshot (1460)" src="https://github.com/user-attachments/assets/e6330511-37fb-4d38-8add-9de0a7d8fe5c" />
<img width="1920" height="1080" alt="Screenshot (1461)" src="https://github.com/user-attachments/assets/3b4b4bc0-1357-4870-85d6-41d8d626e92a" />
<img width="1920" height="1080" alt="Screenshot (1462)" src="https://github.com/user-attachments/assets/3e200124-224c-4cba-9d15-229a85af375b" />

Au lancement de l'application, nous choisissons la première option correspondant à SQLite.

Le programme initialise la base de données locale et crée automatiquement les deux tables nécessaires : `produits` et `clients`.

Nous effectuons ensuite plusieurs tests pour vérifier le fonctionnement de l'application :

- Ajout de plusieurs produits avec leurs noms et leurs prix.
- Affichage de la liste des produits.
- Modification du prix d'un produit à partir de son identifiant.
- Ajout de plusieurs clients avec leurs informations.
- Affichage de la liste des clients.
- Recherche d'un client à partir de son adresse e-mail.

Les tests permettent de vérifier que les opérations d'ajout, de consultation, de modification et de recherche fonctionnent correctement.


**Vérification de l'enregistrement des données**
<img width="1920" height="1080" alt="Screenshot (1463)" src="https://github.com/user-attachments/assets/2d62988b-ae79-42d5-83de-d499e2fcdd17" />
<img width="1920" height="1080" alt="Screenshot (1464)" src="https://github.com/user-attachments/assets/683006c2-2eb0-433b-a5fc-3aa71e78b2e5" />


Après avoir effectué les opérations, nous quittons l'application puis nous la relançons en sélectionnant à nouveau SQLite.

Nous constatons que les produits et les clients précédemment ajoutés sont toujours présents et que le prix modifié est conservé.

Cela confirme que les données sont correctement enregistrées dans le fichier `boutique_noria.db` et qu'elles ne disparaissent pas à la fermeture du programme.


### 3.2. Deuxième cas : utilisation de MySQL
<img width="1920" height="1080" alt="Screenshot (1465)" src="https://github.com/user-attachments/assets/90c68e7d-dab2-4969-bc56-f8981f2ab16a" />
<img width="1920" height="1080" alt="Screenshot (1466)" src="https://github.com/user-attachments/assets/39635515-a0fa-4439-aacb-0fd1db8a7d4a" />
<img width="1920" height="1080" alt="Screenshot (1467)" src="https://github.com/user-attachments/assets/e10ec7ba-a4e7-42f4-98af-4f59a99fd1e8" />
<img width="1920" height="1080" alt="Screenshot (1468)" src="https://github.com/user-attachments/assets/4723de5f-6f8b-4789-93c9-6c67c2c7a2ca" />
<img width="1920" height="1080" alt="Screenshot (1469)" src="https://github.com/user-attachments/assets/a244dd3d-1ff2-4243-87ba-820bc4ef043d" />
<img width="1920" height="1080" alt="Screenshot (1470)" src="https://github.com/user-attachments/assets/6ba4851e-f99a-4d8b-8879-c34570cf2ea0" />
<img width="1920" height="1080" alt="Screenshot (1471)" src="https://github.com/user-attachments/assets/cac7e8e2-eece-4a79-a8f7-1dcbdfb62627" />
<img width="1920" height="1080" alt="Screenshot (1472)" src="https://github.com/user-attachments/assets/fc3d013a-ad26-48fd-9e53-d6e979f6588c" />


Nous relançons ensuite l'application et choisissons cette fois la deuxième option correspondant à MySQL.

Après l'établissement de la connexion avec le serveur, le programme prépare la base de données `boutique_noria` ainsi que les tables nécessaires.

Nous réalisons les mêmes tests que dans le premier cas :

- Ajout et affichage des produits.
- Modification du prix d'un produit.
- Ajout et affichage des clients.
- Recherche d'un client par son adresse e-mail.

Les résultats obtenus sont similaires à ceux de SQLite, car les deux systèmes utilisent les mêmes fonctionnalités et manipulent les mêmes types de données.

La différence réside dans la manière dont les informations sont stockées : SQLite utilise un fichier local, tandis que MySQL utilise une base de données hébergée sur un serveur.



**Vérification de l'enregistrement des données**

<img width="1920" height="1080" alt="Screenshot (1473)" src="https://github.com/user-attachments/assets/73c2b52f-edd4-4ed6-b19d-46b53b090eca" />
<img width="1920" height="1080" alt="Screenshot (1474)" src="https://github.com/user-attachments/assets/eb19b457-5996-4e4c-a0b9-0052dedf7488" />


Pour terminer, nous quittons l'application et nous la relançons une nouvelle fois en choisissant MySQL.

Nous retrouvons les produits et les clients enregistrés précédemment, ainsi que les modifications effectuées.

Ce test confirme que les données sont également conservées dans la base de données MySQL après la fermeture de l'application.





## 4. Conclusion générale

La réalisation de ce mini-projet nous a permis de développer une application complète de gestion de boutique en utilisant Python et la programmation orientée objet.

Nous avons organisé le code en plusieurs modules afin de séparer les entités, la gestion des bases de données et l'interface principale.

L'intégration de SQLite et MySQL nous a permis de comprendre comment une même application peut utiliser deux systèmes de stockage différents tout en conservant les mêmes fonctionnalités.

Enfin, les différents tests réalisés ont permis de vérifier le bon fonctionnement des opérations ainsi que la persistance des données après la fermeture et le redémarrage de l'application.
