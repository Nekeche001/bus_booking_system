from random import randint, choice
import string

def generate_seat_number(available_seat):
    # to genetate a random seat number in range of available sit number
    
    num = randint(1, int(available_seat))
    return num
    


def generate_booking_id():
    # to generate booking id for passrnger
    
    numbers = list(string.digits)# generate digits
    
    # select digits randomly
    a = str(choice(numbers))
    b = str(choice(numbers))
    c = str(choice(numbers))
    d = str(choice(numbers))
    id = "BAU" + a + b + c + d
    return id
