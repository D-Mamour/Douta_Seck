from config.database import Database


class GroupeRepository:

    def create(self, nom):
        """Crée un groupe dans la base de données."""
        connection = Database.get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO groupes(nom)
        VALUES(%s)
        """

        cursor.execute(query, (nom,))

        connection.commit()
        connection.close()

    def get_all(self):
        """Récupère tous les groupes de la base de données."""
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM groupes"

        cursor.execute(query)

        groupes = cursor.fetchall()

        connection.close()

        return groupes
