from config.database import Database


class CreneauRepository:

    def create(self, heure_debut, heure_fin):
        """Crée un créneau horaire dans la base de données."""

        connection = Database.get_connection()
        cursor = connection.cursor()
        query = """      
        INSERT INTO creneaux(
            heure_debut,
            heure_fin
        )
        VALUES(%s, %s)
        """

        cursor.execute(query, (heure_debut, heure_fin))

        connection.commit()
        connection.close()

    def get_all(self):
        """Récupère tous les créneaux horaires de la base de données."""
        connection = Database.get_connection()
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM creneaux"

        cursor.execute(query)

        creneaux = cursor.fetchall()

        connection.close()

        return creneaux
        
