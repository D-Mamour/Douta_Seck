# Reservation Douta Seck

Application backend Python orientée objet permettant de gérer les réservations de la salle polyvalente du Centre Culturel Douta Seck.

---

# Objectif du projet

Cette application permet :

* d’authentifier un administrateur
* de gérer les groupes
* de gérer les créneaux horaires
* d’effectuer des réservations
* d’afficher le planning journalier
* d’afficher les créneaux disponibles
* de garantir l’absence de conflits d’horaires grâce à MySQL

---f

# Technologies utilisées

* Python
* MySQL
* bcrypt
* mysql-connector-python

---

# Architecture du projet

```txt
reservation_douta_seck/
│
├── app.py
│
├── config/
│   └── database.py
│
├── models/
│   ├── admin.py
│   ├── groupe.py
│   ├── creneau.py
│   └── reservation.py
│
├── repositories/
│   ├── admin_repository.py
│   ├── groupe_repository.py
│   ├── creneau_repository.py
│   └── reservation_repository.py
│
├── services/
│   ├── auth_service.py
│   ├── groupe_service.py
│   ├── creneau_service.py
│   └── reservation_service.py
│
├── ui/
│   └── menu.py
│
├── scripts/
│   └── create_admin.py
│
└── sql/
    └── schema.sql
```

---

# Installation

## 1. Cloner le projet

```bash
git clone <url-du-projet>
```

---

## 2. Installer les dépendances

```bash
pip install mysql-connector-python bcrypt
```

---

# Configuration de la base de données

## 1. Créer la base MySQL

Exécuter le fichier :

```sql
sql/schema.sql
```

---

## 2. Configurer MySQL

Modifier le fichier :

```python
config/database.py
```

Puis adapter :

```python
host="localhost",
user="root",
password="",
database="reservation_douta_seck"
```

---

# Création d’un administrateur

Lancer :

```bash
python scripts/create_admin.py
```

Puis saisir :

* login
* mot de passe

Le mot de passe sera automatiquement hashé avec bcrypt.

---

# Lancer l’application

```bash
python app.py
```

---

# Fonctionnalités

## Authentification

* login sécurisé
* hash du mot de passe avec bcrypt

---

## Gestion des groupes

* ajouter un groupe
* afficher les groupes

---

## Gestion des créneaux

* ajouter un créneau
* afficher les créneaux

---

## Gestion des réservations

* réserver un créneau
* empêcher les conflits d’horaires
* afficher le planning journalier
* afficher les disponibilités

---

# Sécurité

Les mots de passe sont sécurisés avec :

* bcrypt
* hashage
* salt automatique

---

# Garantie anti-conflit

Le système empêche deux réservations sur le même créneau grâce à :

```sql
UNIQUE(date_reservation, creneau_id)
```

---

# Améliorations possibles

* API REST avec Flask
* FastAPI
* JWT
* interface web
* Docker
* tests unitaires
* logs
* gestion multi-salles
* rôles utilisateurs
* export PDF

