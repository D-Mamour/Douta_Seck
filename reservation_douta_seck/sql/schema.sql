CREATE DATABASE reservation_douta_seck;

USE reservation_douta_seck;

CREATE TABLE admins (
    id INT PRIMARY KEY AUTO_INCREMENT,
    login VARCHAR(100) UNIQUE NOT NULL,
    mot_de_passe VARCHAR(255) NOT NULL
);

CREATE TABLE groupes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE creneaux (
    id INT PRIMARY KEY AUTO_INCREMENT,
    heure_debut TIME NOT NULL,
    heure_fin TIME NOT NULL
);

CREATE TABLE reservations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    date_reservation DATE NOT NULL,
    groupe_id INT NOT NULL,
    creneau_id INT NOT NULL,

    FOREIGN KEY (groupe_id)
    REFERENCES groupes(id),

    FOREIGN KEY (creneau_id)
    REFERENCES creneaux(id),

    UNIQUE(date_reservation, creneau_id)
);
