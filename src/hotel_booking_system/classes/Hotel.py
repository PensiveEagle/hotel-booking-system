from typing import Any

class Hotel():
    def __init__(self, hotel_details: dict[str, Any]):
        self.id = str(hotel_details["hotel_id"])
        self.name = str(hotel_details["hotel_name"])
        self.capacity = str(hotel_details["hotel_capacity"])
        self.city = str(hotel_details["hotel_city"])
        self.available = str(hotel_details["hotel_available"])
        
    def __str__(self):
        return f"""\nHotel ID: {self.id}\nHotel Name: {self.name}\nHotel City: {self.city}\nHotel Capacity: {self.capacity}\nHotel Availability: {self.available}
        """
    
    def book(self, customer_name: str):
        booking = Booking(customer_name, self)
        self.available = "no"
        
        
class Booking():
    def __init__(self, customer_name: str, hotel: Hotel):
        print(f"Created a hotel booking for {customer_name} at {hotel.name}!\nYour booking has a capacity of {hotel.capacity}")