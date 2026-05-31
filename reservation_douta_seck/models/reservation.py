class Reservation:

    def __init__(self,
                 reservation_id,
                 date_reservation,
                 groupe_id,
                 creneau_id):

        self.__id = reservation_id
        self.__date_reservation = date_reservation
        self.__groupe_id = groupe_id
        self.__creneau_id = creneau_id
