class Creneau:

    def __init__(self, creneau_id, heure_debut, heure_fin):
        self.__id = creneau_id
        self.__heure_debut = heure_debut
        self.__heure_fin = heure_fin

    @property
    def id(self):
        return self.__id
