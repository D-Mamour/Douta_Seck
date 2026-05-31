from repositories.reservation_repository import ReservationRepository


class ReservationService:

    def __init__(self):
        self.reservation_repository = ReservationRepository()

    def reserver(self,
                 date_reservation,
                 groupe_id,
                 creneau_id):

        self.reservation_repository.create_reservation(
            date_reservation,
            groupe_id,
            creneau_id
        )
