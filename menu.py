from bus_booking_features import add_bus, view_buses, book_seat, view_booking, cancel_booking
import csv

# storage for added bus
buses = [{"bus name": "ABC Transport", "route": "Lagos→Abuja", "departure time": "8:00AM", "available seats": "50", "price": "35000"}] 

#storage for booked seats
booked_seats = [{"passenger": "Nekeche", "selected bus": "ABU", "route": "Lagos>Abuja", "travel date": "28/10/2026", "seat number": "10", "booking id": "BAU1234", "phone number": "09151972555"}]

# csv files
saved_buses , saved_bookings = "saved_buse.csv" , "saved_bookings.csv"


# storage for features
menu = [ "Add Bus", "View Buses", "Book Seat", "View Booking", "Cancel Booking", "Exit"]

# display logo/message
print("=" * 5, "BUS BOOKING SYSTEM", "=" *5)

print("\n") # to give gap

# display features
for feature_index, feature in enumerate(menu):
    print(str(feature_index + 1) + ". " +feature)
    
print("\n")  # give gap
  
# get continueos command from user to perform features
while True:
    # get command from user
    command_for_feature = input("enter feature: ")
    if command_for_feature == "1" or command_for_feature.lower() == "add bus":
        # add bus
        store_bus = add_bus(input("bus name: "), input("route: "), input("departure time: "), input("available seat: "), input("price: "))
        buses.append(store_bus)
        
        # store bus in csv file
        with open(saved_buses, "w", newline = "") as file:
            fieldnames = ["bus name", "route", "departure time", "available seats", "price"]
            content = csv.DictWriter(file, fieldnames = fieldnames)
            content.writeheader()
            content.writerows(buses)
        print("\nBus added successfully✓")
          
       
        # continue adding bus or stop
        while True:
            continue_adding_bus = input("\ncontiue adding bus? (Yes/No): ")
            if continue_adding_bus.lower() == "no":
                break
            elif continue_adding_bus.lower() == "yes":
                
                # add bus
                con_store_bus = add_bus(input("bus name: "), input("route: "), input("departure time: "), input("available seat: "), input("price: "))
                buses.append(con_store_bus)
                
                # store bus in csv file
                with open(saved_buses, "w", newline = "") as file:
                    fieldnames = ["bus name", "route", "departure time", "available seats", "price"]
                    content = csv.DictWriter(file, fieldnames = fieldnames)
                    content.writeheader()
                    content.writerows(buses)
                print("\nBus added successfully✓")
                
                                               
    
    # perform another feature
    elif command_for_feature == "2" or command_for_feature == "view buses": 
        
        # display buses
        view_buses(saved_buses)
       
    
    
    # perform another feature 
    elif command_for_feature == "3" or command_for_feature == "book seat":
        
        # book seat
        booking = book_seat(input("passenger name: "), input("selected bus: "), input("route: "), input("travel date: "), input("phone number: "), input("available seats: "), saved_bookings)
        booked_seats.append(booking)
        
        # store bookings in csv
        with open(saved_bookings, "w", newline = "") as file:
            fieldnames = ["passenger", "selected bus", "route", "travel date", "seat number", "booking id", "phone number"]
            writer = csv.DictWriter(file, fieldnames = fieldnames)
            writer.writeheader()
            writer.writerows(booked_seats)
        
        #contiue booking seat
        while True:
            continue_booking_seat = input("\ncontinue booking seat (Yes/No): ")
            #check
            if continue_booking_seat.lower() == "no":
                break
            elif continue_booking_seat.lower() == "yes":
                con_booking = book_seat(input("passenger name: "), input("selected bus: "), input("route: "), input("travel date: "), input("phone number: "), input("available seats"), saved_bookings)
                booked_seats.append(con_booking)
                
                # store bookings in csv
                with open(saved_bookings, "w", newline = "") as file:
                    fieldnames = ["passenger", "selected bus", "route", "travel date", "seat number", "booking id", "phone number"]
                    writer = csv.DictWriter(file, fieldnames = fieldnames)
                    writer.writeheader()
                    writer.writerows(booked_seats)
                    
                
    # perform another feature
    elif command_for_feature == "4" or command_for_feature.lower() == "view booking":
        
        # dispaly booking
        view_booking(input("enter booking id: "), saved_bookings)
       
       
    # perform another feature
    elif command_for_feature == "5" or command_for_feature.lower() == "cancel booking":
        # remove booking
        cancel_booking(input("enter booking id: "), saved_bookings)
        
    
    
    #perform another feature
    elif command_for_feature == "6" or command_for_feature.lower() =="exit":
        print("Good Bye!")
        break

             