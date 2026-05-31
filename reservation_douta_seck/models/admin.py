class Admin:

    def __init__(self, admin_id, login, mot_de_passe):
        self.__id = admin_id
        self.__login = login
        self.__mot_de_passe = mot_de_passe

    @property
    def id(self):
        """Retourne l'identifiant de l'administrateur."""
        return self.__id

    @property
    def login(self):
        """Retourne le login de l'administrateur."""
        return self.__login

    @property
    def mot_de_passe(self):
        """Retourne le mot de passe de l'administrateur."""
        return self.__mot_de_passe
