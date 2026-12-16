from .functions.hotel_functions import *
from .functions.user_functions import *

data_filepath: str = "public/placeholder_data/hotels.csv"
hotel_list = generate_hotel_list(data_filepath)

display_hotels(hotel_list)

provided_id = get_hotel_id()

for hotel in hotel_list:
    if provided_id == hotel.id:
        if hotel.available == "yes":
            hotel.book(customer_name = get_user_name())
        else:
            print("Hotel not available")
            
update_hotels_data(data_filepath, hotel_list)
