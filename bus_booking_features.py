from bus_template import Bus
from auxiliary_functions import generate_seat_number, generate_booking_id
from booking_template import Booking

buses = [] # storage for buses
booked_seats = [] # storage for booked seats

# FEATURE1 - ADD BUS
def add_bus(bus_name, route, departure_time, available_seats, price):
     # to allow creation and storage of bus
    
    bus = Bus(bus_name, route,    departure_time, available_seats, price)
    bus_sample = bus.bus_info()
    return bus_sample
    

# FEATURE2 - VIEW BUSES
def view_buses(): 
    # to display all stored buses
  
    for bus_index, bus in enumerate(buses):
        bus_name = bus["bus name"]
        route = bus["route"]
        departure_time = bus["departure time"]
        available_seats = bus["available seats"]
        price = bus["price"]
    
        bus_sample = f"{str(bus_index + 1)}. |{bus_name}|{route}|{departure_time}|{available_seats} seats|#{price}"
        print(bus_sample)
        

# FEATURE3- BOOK SEAT
def book_seat(passenger_name, selected_bus, route, travel_date, phone_number, available_seats):
    # to collect and store passenger info
    
    
    # assign seat number
    seat_number = generate_seat_number(available_seats)
    
    # assign booking id
    booking_id = generate_booking_id()
    
    # create booking info
    book = Booking(passenger_name, selected_bus, route, travel_date, seat_number, booking_id, phone_number)
    book_sample = book.booking_info()
    print("Booking sucessful✓")
    print(f"Booking ID: {booking_id}")
    print(f"Seat Number: {seat_number}")
    return book_sample
    
    
# FEATURE4– VIEW BOOKING
def view_booking(booking_id):
    # to display booked seat using booking id 
    
    # loop through the list of booked_seats
    for booked_seat in booked_seats:#dict
        if booked_seat["booking id"] == booking_id: # check for id in dict
            passenger_name = booked_seat["passenger"]
            selected_bus = booked_seat["selected bus"]
            route = booked_seat["route"]
            travel_date = booked_seat["travel date"]
            seat_number = booked_seat["seat number"]
            stored_booking_id = booked_seat["booking id"]
            phone_number = booked_seat["phone number"]
            print(f"Passenger Name: {passenger_name}")
            print(f"Selected Bus: {selected_bus}")
            print(f"Travel Route: {route}")
            print(f"Travel Date: {travel_date}")
            print(f"Seat Number: {seat_number}")
            print(f"Booking ID: {stored_booking_id}")
            print(f"Phone Number: {phone_number}")
        
    
# FEATURE5 - CANCEL BOOKING
def cancel_booking(booking_id):
     # to remove booking from booked_seats
     
     # loop through list of booked_seats
     for booked_seat in booked_seats: #dict
        if booked_seat["booking id"] == booking_id: # check for id in dict
            del booked_seat
            print("\nBooking Canceled Sucessfully!")





buses.append(add_bus("abc", "x-y", "8:00am", 20, 35000))
buses.append(add_bus("xyx", "a-b", "7:00am", 13, 50000))
print(buses)
view_buses()
book = book_seat("Nekeche", "abc", "x-y", "28/10/2026", "09151972555", "20")
booked_seats.append(book)
print(booked_seats)
view_booking("BAU1234")
cancel_booking("BAU1234")
