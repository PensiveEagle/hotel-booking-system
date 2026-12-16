import pandas as pd
from ..classes.Hotel import Hotel

def get_hotel_id() -> str:
    hotel_id = input("Enter the ID of the hotel you would like to book: ")
    return hotel_id

def generate_hotel_list(csv_path: str) -> list[Hotel]:
    hotels_dataframe = pd.read_csv(csv_path)
    hotel_list: list[Hotel] = []
    
    for index, row in hotels_dataframe.iterrows():
         hotel_details = {"hotel_id": row["id"], "hotel_name": row["name"], "hotel_capacity": row["capacity"], "hotel_city": row["city"], "hotel_available": row["available"]}
         hotel = Hotel(hotel_details)
         hotel_list.append(hotel)
    
    return hotel_list

def display_hotels(hotel_list: list[Hotel]) -> None:
    print("===")
    
    for hotel in hotel_list:
        print(hotel)
        print("===")
        
        
def update_hotels_data(csv_path: str, hotel_list: list[Hotel]) -> None:
    hotels_details = []
    for hotel in hotel_list:
        hotels_details.append(hotel.__dict__)
    hotels_dataframe = pd.DataFrame(hotels_details)
    hotels_dataframe.to_csv(csv_path, index = False)