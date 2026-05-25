# Panier Ekinox : Back to the Future

Application web minimaliste et intuitive réalisée avec Streamlit permettant de calculer le montant total d'un panier de DVD. L'application intègre une logique métier spécifique qui applique automatiquement des remises dégressives sur la saga Back to the Future.

## Fonctionnalités

- Saisie simplifiée : entrez la liste des films directement dans une zone de texte, un film par ligne.
- Normalisation intelligente : l'algorithme détecte automatiquement les films de la saga Back to the Future, indépendamment de la casse ou des espaces.
- Système de remises sur la saga :
  - 10% de remise si le panier contient 2 volumes uniques différents de la saga.
  - 20% de remise si le panier contient les 3 volumes uniques de la saga.
- Tarification mixte : gestion des films hors saga à un tarif standard fixe de 20 €.

## Structure du projet

```text
dvd_app_min/
├── .gitignore
├── README.md
├── app_min.py
├── pricing_min.py
└── requirements.txt
```

## Installation et lancement

### 1. Cloner le dépôt

```bash
git clone https://github.com/VOTRE_NOM_UTILISATEUR/VOTRE_DEPOT.git
cd dvd_app_min
```

### 2. Créer et activer un environnement virtuel

Sur macOS / Linux :

```bash
python3 -m venv venv
source venv/bin/activate
```

Sur Windows :

```bash
python -m venv venv
.\\venv\\Scripts\\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Lancer l'application

```bash
streamlit run app_min.py
```

L'application sera accessible par défaut à l'adresse `http://localhost:8501`.

## Technologies utilisées

- [Python 3](https://www.python.org/)
- [Streamlit](https://streamlit.io/)