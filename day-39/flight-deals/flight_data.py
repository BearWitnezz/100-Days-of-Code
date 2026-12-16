# TODO 1: Give the FlightData class an __init__ that takes price, origin_airport, destination_airport, out_date and return_date, and saves each one on self.
#   Nudge: same idea as self._api_key in FlightSearch, just with five inputs instead of none.
# TODO 2: Start find_cheapest_flight(data, return_date): combine data's best_flights and other_flights into one list, and if that list is empty, return a FlightData filled with "N/A".
#   Nudge: two lists join with +, and dict.get("key", []) gives an empty list instead of crashing when a key is missing.
# TODO 3: Loop through all_flights and keep track of the cheapest flight so far, skipping any flight that has no "price".
#   Nudge: start with cheapest_flight = None before the loop, and wrap the price check in try / except KeyError.
# TODO 4: Return a FlightData built from cheapest_flight (price, origin, destination, out date, return date).
#   Nudge: the airports and date live inside cheapest_flight["flights"], with the first leg at [0] and the last leg at [-1]. return_date is already a parameter.

# ==================== FlightData Class ====================

class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date

# ==================== Find the Cheapest Flight ====================

def find_cheapest_flight(data, return_date):
    all_flights = data.get("best_flights", []) + data.get("other_flights", [])
    if len(all_flights) == 0:
        return FlightData(
            price="N/A",
            origin_airport="N/A",
            destination_airport="N/A",
            out_date="N/A",
            return_date="N/A",
        )
    cheapest_flight = None
    lowest_price = None

    for flight in all_flights:
        try:
            price = flight["price"]
        except KeyError:
            print("No price for this flight, skipping.")
        else:
            if lowest_price == None or price < lowest_price:
                lowest_price = price
                cheapest_flight = flight
    price = lowest_price
    origin = cheapest_flight["flights"][0]["departure_airport"]["id"]
    destination = cheapest_flight["flights"][-1]["arrival_airport"]["id"]
    out_date = cheapest_flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
    return FlightData(
        price=price,
        origin_airport=origin,
        destination_airport=destination,
        out_date=out_date,
        return_date=return_date,
    )    