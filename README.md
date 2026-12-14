# 🎬 CineHub

Application web de catalogue de films développée avec **Django**. Les visiteurs consultent les films, les utilisateurs connectés peuvent en proposer et les noter.

## Fonctionnalités

- Liste des films, triés par année de sortie
- Page de détail d'un film (réalisateur, genre, année, bande-annonce)
- Filtrage par **genre** et par **réalisateur**
- **Inscription**, connexion et déconnexion des utilisateurs
- **Proposition de films** (réservée aux utilisateurs connectés) : un film proposé n'est visible qu'après approbation par un administrateur
- **Notation** des films de 1 à 5 : une seule note par utilisateur et par film, modifiable
- Affichage de la **moyenne** et du nombre de notes
- Validation des formulaires (année entre 1888 et 2030, titre unique)

## Technologies

- Python 3
- Django
- SQLite (base de données par défaut)
- HTML (templates Django)

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/AndryMorgan-Rage/django_phyton.git
cd django_phyton
```

### 2. Créer et activer un environnement virtuel

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Sous macOS / Linux :

```bash
source .venv/bin/activate
```

### 3. Installer Django

```bash
pip install django
```

### 4. Créer la base de données

```bash
python manage.py migrate
```

### 5. Créer un compte administrateur

```bash
python manage.py createsuperuser
```

### 6. Lancer le serveur

```bash
python manage.py runserver
```

Ouvre ensuite <http://127.0.0.1:8000/> dans ton navigateur.

> Les commandes `python manage.py ...` se lancent toujours depuis le dossier qui contient `manage.py`.

## Utilisation

| Page | URL | Accès |
|---|---|---|
| Liste des films | `/` | Public |
| Détail d'un film | `/films/<id>/` | Public |
| Films par genre | `/genre/<genre>/` | Public |
| Films par réalisateur | `/realisateur/<nom>/` | Public |
| Inscription | `/inscription/` | Public |
| Proposer un film | `/proposer/` | Connecté |
| Noter un film | `/films/<id>/noter/` | Connecté (POST) |
| Administration | `/admin/` | Administrateur |

Pour approuver un film proposé : va sur `/admin/`, ouvre **Films**, coche la case **approuvé** puis enregistre.

## Structure du projet

```
cinehub/
├── manage.py
├── cinehub/          # Réglages du projet (settings, urls)
└── films/            # Application principale
    ├── models.py     # Film, Note
    ├── forms.py      # FilmForm, NoteForm
    ├── views.py      # Vues
    ├── urls.py       # Routes
    ├── admin.py
    ├── migrations/
    └── templates/
        └── films/    # Templates HTML
```

## Modèles

- **Film** : titre, réalisateur, genre, année de sortie, bande-annonce, état d'approbation
- **Note** : film, utilisateur, valeur (1 à 5), date de création. Une contrainte d'unicité empêche un utilisateur de noter deux fois le même film.

## Auteur

Projet réalisé par **AndryMorgan-Rage** dans le cadre d'un cours sur Django.
