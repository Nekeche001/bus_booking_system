class Bus:
    # create a template for a bus
    def __init__(self, bus_name, route, departure_time, available_seats, price):
        self.bus_name = bus_name
        self.route = route
        self.departure_time = departure_time
        self.available_seats = available_seats
        self.price = price
        
    def bus_info(self):            
        # create a dictionary storage for bus
        bus = {
            "bus name": self.bus_name,
            "route": self.route,
            "departure time": self.departure_time,
            "available seats": self.available_seats,
            "price": self.price          
            }
        return bus
