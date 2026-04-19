# scan a directory for any files that have been edited in the last 24 hours and print their names and the time they were last modified.
import argparse
from typing import List, Dict, Any



items = List[Dict[str, Any]]
prices = List[int]
location = List[Dict[str, Any]]
Available_foods = List[str]


def client_order() -> argparse:
    ### Collect cleitn order

    args = argparse.ArgumentParser(description="collecting customer orders")
    args.add_argument('--items', type=str, help='Please enter an item')
    args.add_argument('--price', type=int, help="Please enter a price for the item")
    args.add_argument('--location', type=str, help="You need to add a location")

    arg = args.parse_args()

    ## check for 
    if not items:
        raise ValueError("Items cannot be empty. Please provide at least one item.")
    if not prices:
        raise ValueError("Prices cannot be empty. Please provide at least one price.")
    if not location:
        raise ValueError("Location cannot be empty. Please provide a location.")
    
    if not isinstance(arg.items, str):
        raise TypeError("Invalid input type for items. Please provide a string.")
    if not isinstance(arg.price, int):
        raise TypeError("Invalid input type for price. Please provide an integer.")
    if not isinstance(arg.location, str):
        raise TypeError("Invalid input type for location. Please provide a string.")
    
    return arg

def process_order(items: items, price: prices, location: location) -> Dict[str, Any]:
    if len(items) == 0:
        raise ValueError("Items list cannot be empty. Please provide at least one item.")
    if price <= 0:
        raise ValueError("Price must be greater than zero. Please provide a valid price.")
    if not location:
        raise ValueError("Location cannot be empty. Please provide a location.")
    
    order_summary = {
        'items': items,
        'price': price,
        'location': location
    }
    return order_summary

if __name__ == "__main__":
    client_request = client_order()
    order_summary = process_order(client_request.items, client_request.price, client_request.location)
    print("Order Summary:")
    print(f"Items: {order_summary['items']}")
    print(f"Price: {order_summary['price']}")
    print(f"Location: {order_summary['location']}")