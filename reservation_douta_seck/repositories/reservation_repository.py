from config.database import Database
from mysql.connector import Error


class ReservationRepository:

    def create_reservation(self,
                           date_reservation,
                           groupe_id,
                           creneau_id):
        """Crée une réservation dans la base de données."""

        try:

            connection = Database.get_connection()
            cursor = connection.cursor()

            query = """
            INSERT INTO reservations(
                date_reservation,
                groupe_id,
                creneau_id
            )
            VALUES(%s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    date_reservation,
                    groupe_id,
                    creneau_id
                )
            )

            connection.commit()

            print("Réservation créée avec succès.")

        except Error:
            print("Conflit : créneau déjà réservé.")

        finally:
            connection.close()
