class Passenger:
    # to create a template for passenger
    def __init__(self, name , phone_number, seat_number):
        self.name = name
        self.phone_number = phone_number
        self.seat_number = seat_number
        
    def passenger_info(self):
        # store passenger info
        passenger = {
            "name": self.name,
            "phone number": self.phone_number,
            "seat number" : self.seat_number
             }
        return passenger
