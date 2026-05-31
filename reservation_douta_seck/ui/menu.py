from services.auth_service import AuthService
from services.groupe_service import GroupeService
from services.creneau_service import CreneauService
from services.reservation_service import ReservationService


class Menu:

    def __init__(self):
        """Initialise le menu principal de l'application."""

        self.auth_service = AuthService()
        self.groupe_service = GroupeService()
        self.creneau_service = CreneauService()
        self.reservation_service = ReservationService()

    def login(self):
        """"Affiche le menu de connexion et authentifie l'administrateur."""

        print("=== AUTHENTIFICATION ===")

        login = input("Login : ")
        password = input("Mot de passe : ")

        is_connected = self.auth_service.authenticate(
            login,
            password
        )

        if not is_connected:
            print("Connexion refusée.")
            return False

        print("Connexion réussie.")
        return True

    def show(self):
        """Affiche le menu principal de l'application après authentification. Permet de gérer les groupes, les créneaux et les réservations."""

        connected = self.login()

        if not connected:
            return

        while True:

            print("\n=== MENU PRINCIPAL ===")
            print("1. Ajouter un groupe")
            print("2. Afficher les groupes")
            print("3. Ajouter un créneau")
            print("4. Afficher les créneaux")
            print("5. Réserver un créneau")
            print("6. Quitter")

            choix = input("Choix : ")

            if choix == "1":

                nom = input("Nom du groupe : ")

                self.groupe_service.ajouter_groupe(nom)

            elif choix == "2":

                self.groupe_service.afficher_groupes()

            elif choix == "3":

                heure_debut = input("Heure début : ")
                heure_fin = input("Heure fin : ")

                self.creneau_service.ajouter_creneau(
                    heure_debut,
                    heure_fin
                )

            elif choix == "4":

                self.creneau_service.afficher_creneaux()

            elif choix == "5":

                date = input("Date YYYY-MM-DD : ")
                groupe_id = input("ID Groupe : ")
                creneau_id = input("ID Créneau : ")

                self.reservation_service.reserver(
                    date,
                    groupe_id,
                    creneau_id
                )

            elif choix == "6":

                print("Au revoir.")
                break

            else:

                print("Choix invalide.")
