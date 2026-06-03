from bus_template import Bus
from auxiliary_functions import generate_seat_number, generate_booking_id
from booking_template import Booking
import csv
#from menu import saved_bookings


# FEATURE1 - ADD BUS
def add_bus(bus_name, route, departure_time, available_seats, price):
     # to allow creation and storage of bus
    
    bus = Bus(bus_name, route,    departure_time, available_seats, price)
    bus_sample = bus.bus_info()
    return bus_sample
    

# FEATURE2 - VIEW BUSES
def view_buses(saved_buses): 
    # to display all stored buses
    
    # open csv file
    with  open(saved_buses, "r") as file:
        reader = csv.DictReader(file)
        for bus_index, bus in enumerate(reader, start = 1):
            bus_name = bus["bus name"]
            route = bus["route"]
            departure_time = bus["departure time"]
            available_seats = bus["available seats"]
            price = bus["price"]
        
            bus_sample = f"{str(bus_index)}. |{bus_name}|{route}|{departure_time}|{available_seats} seats|#{price}"
            print(bus_sample)
    
        

# FEATURE3- BOOK SEAT
def book_seat(passenger_name, selected_bus, route, travel_date, phone_number, available_seats, saved_bookings):
    # to collect and store passenger info
    
    
    # assign seat number
    #check for invalid input
    try:
        seat_number  = generate_seat_number(available_seats)
        
        # assign booking id
        booking_id = generate_booking_id()
        
        # create booking info
        book = Booking(passenger_name, selected_bus, route, travel_date, seat_number, booking_id, phone_number)
        book_sample = book.booking_info()
        print("\nBooking sucessful✓")
        print(f"Booking ID: {booking_id}")
        print(f"Seat Number: {seat_number}\n")
        return book_sample
        
    except ValueError:
        message = ("\nInvalid input for available seats; input must only be a  number from 0 upward.")
        print(message)
        return 
        
    
# FEATURE4– VIEW BOOKING
def view_booking(booking_id, saved_bookings):
    # to display booked seat using booking id
    found = False
        
    # open csv file
    with open(saved_bookings, "r") as file:
        reader = csv.DictReader(file)
        
        # loop through the list of booked_seats
        for booked_seat in reader:#dict
            if booked_seat["booking id"] == booking_id: # check for id in dict
                found = True
                passenger_name = booked_seat["passenger"]
                selected_bus = booked_seat["selected bus"]
                route = booked_seat["route"]
                travel_date = booked_seat["travel date"]
                seat_number = booked_seat["seat number"]
                stored_booking_id = booked_seat["booking id"]
                phone_number = booked_seat["phone number"]
                print(f"\nPassenger Name: {passenger_name}")
                print(f"Selected Bus: {selected_bus}")
                print(f"Travel Route: {route}")
                print(f"Travel Date: {travel_date}")
                print(f"Seat Number: {seat_number}")
                print(f"Booking ID: {stored_booking_id}")
                print(f"Phone Number: {phone_number}")
                break
    if not found:
            print("Booking not found")                
            
            
        
    
# FEATURE5 - CANCEL BOOKING
def cancel_booking(booking_id, saved_bookings):

    wanted_bookings = []
    found = False

    with open(saved_bookings, "r") as file:
        reader = csv.DictReader(file)

        for booked_seat in reader:

            if booked_seat["booking id"] == booking_id:
                found = True
            else:
                wanted_bookings.append(booked_seat)

    with open(saved_bookings, "w", newline="") as file:

        fieldnames = [
            "passenger",
            "selected bus",
            "route",
            "travel date",
            "seat number",
            "booking id",
            "phone number"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(wanted_bookings)

    if found:
        print("\nBooking Cancelled Successfully!")
    else:
        print("\nBooking ID not found!")
            
            
                
                
                
    
