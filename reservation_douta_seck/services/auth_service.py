import bcrypt
from repositories.admin_repository import AdminRepository


class AuthService:

    def __init__(self):
        self.admin_repository = AdminRepository()

    def authenticate(self,
                     login,
                     mot_de_passe):
        """Authentifie un administrateur en vérifiant ses informations de connexion."""

        admin = self.admin_repository.login(
            login,
            mot_de_passe
        )

        return admin is not None

    def hash_password(self, password):
        """Hash un mot de passe en utilisant bcrypt."""

        hashed = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        return hashed.decode("utf-8")
