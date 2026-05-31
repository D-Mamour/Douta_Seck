class Groupe:

    def __init__(self, groupe_id, nom):
        self.__id = groupe_id
        self.__nom = nom

    @property
    def id(self):
        return self.__id

    @property
    def nom(self):
        return self.__nom
