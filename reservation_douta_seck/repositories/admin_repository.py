from config.database import Database
import bcrypt


class AdminRepository:
    
    """Gère les opérations liées aux administrateurs dans la base de données."""
    def login(self, login, mot_de_passe):
        """Vérifie les informations de connexion d'un admin."""
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT * FROM admins
        WHERE login = %s
        """

        cursor.execute(query, (login,))

        admin = cursor.fetchone()

        connection.close()

        if not admin:
            return None

        hashed_password = admin["mot_de_passe"]

        is_valid = bcrypt.checkpw(
            mot_de_passe.encode("utf-8"),
            hashed_password.encode("utf-8")
        )

        if is_valid:
            return admin

        return None
