class Booking:
  # to create a template for booking bus
  def __init__(self, passenger, selected_bus, route, travel_date, seat_number, booking_id, phone_number):
    self.passenger = passenger
    self.selected_bus = selected_bus
    self.route = route
    self.travel_date = travel_date
    self.seat_number = seat_number
    self.booking_id = booking_id
    self.phone_number = phone_number
  
  def booking_info(self):
    # store booking information
    booked = {
      "passenger": self.passenger,
      "selected bus": self.selected_bus,
      "route": self.route,
      "travel date": self.travel_date,
      "seat number": self.seat_number,
      "booking id": self.booking_id,
      "phone number": self.phone_number
    }
    return booked
