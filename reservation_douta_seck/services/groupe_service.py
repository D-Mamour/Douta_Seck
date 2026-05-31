from repositories.groupe_repository import GroupeRepository


class GroupeService:

    def __init__(self):
        """Initialise le service de gestion des groupes."""
        self.groupe_repository = GroupeRepository()

    def ajouter_groupe(self, nom):
        """Crée un groupe dans la base de données."""
        self.groupe_repository.create(nom)

    def afficher_groupes(self):
        """Affiche tous les groupes disponibles."""
        
        groupes = self.groupe_repository.get_all()

        for groupe in groupes:
            print(f"{groupe['id']} - {groupe['nom']}")
