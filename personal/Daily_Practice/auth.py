### A small script for resturant manager

import argparse
from typing import List, Dict, Any, Iterator, Optional
import logging

logging.basicConfig(level=logging.INFO)


Items = List[Dict[str, Any]]
Prices = Dict[int, float]
Available = Dict[str, bool]
locations = List[str]


def get_client_request() -> Dict[str, Any]:
    ## asking the client to enter his food choices, price and location
    args = argparse.ArgumentParser(description='Restaurant Order System')
    args.add_argument('--items', nargs='+', help='List of food items')
    args.add_argument('--price', type=float, help='Price of the order')
    args.add_argument('--location', type=str, help='Location of the order')

    # if not isinstance(args.parse_args().price, float) or not isinstance(args.parse_args().items, list) or not isinstance(args.parse_args().location, str):
    #     raise TypeError("Invalid input type. Please provide --items as a list, --price as a float, and --location as a string.")
    #     # print("Argument is required. Please provide --items, --price, and --location.")
    #     # return argparse.Namespace(items=[], price=0.0, location="")

    # if not any(vars(args.parse_args()).values()):
    #     print("Argument is required. Please provide --items, --price, and --location.")
    #     # if not 
    #     return argparse.Namespace(items=[], price=0.0, location="")

    return args.parse_args()


def process_order(items: Items, price: Prices, Location: locations) -> Dict[str, Any]:
    order_summary = {
        'items' : items,
        'price' : price,
        'location' : Location
    }
    return order_summary

def main():
    client_request = get_client_request()
    # if client_request.items == [] or client_request.price == 0.0 or client_request.location == "":
    #     print("Invalid input. Please provide valid --items, --price, and --location.")
    #     return
    order_summary = process_order(client_request.items, client_request.price, client_request.location)
    print("Order Summary:")
    print(f"Items: {order_summary['items']}")
    print(f"Price: {order_summary['price']}")
    print(f"Location: {order_summary['location']}")

if __name__ == "__main__":
    main()




# args = argparse.Namespace()
# args.input_file = 'input.txt'
# args.output_file = 'output.txt'

# def ars_parser() -> argparse.Namespace:
#     parser = argparse.ArgumentParser(description='Process some files.')
#     parser.add_argument('--input_file', type=str, required=True, help='Path to the input file')
#     parser.add_argument('--output_file', type=str, required=True, help='Path to the output file')
    
#     return parser.parse_args()

# if __name__ == "__main__":
#     args = ars_parser()
#     print(f"Input file: {args.input_file}")
#     print(f"Output file: {args.output_file}")


