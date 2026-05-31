from repositories.creneau_repository import CreneauRepository


class CreneauService:

    def __init__(self):
        self.creneau_repository = CreneauRepository()

    def ajouter_creneau(self,
                        heure_debut,
                        heure_fin):
        """Crée un créneau horaire dans la base de données."""

        self.creneau_repository.create(
            heure_debut,
            heure_fin
        )

    def afficher_creneaux(self):
        """Affiche tous les créneaux horaires disponibles."""

        creneaux = self.creneau_repository.get_all()

        for creneau in creneaux:
            print(
                f"{creneau['id']} - "
                f"{creneau['heure_debut']} -> "
                f"{creneau['heure_fin']}"
            )
