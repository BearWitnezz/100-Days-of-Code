# TODO 3: Give FlightData a 6th input, stops, and save it on self.
#   Nudge: same as how you save price. The "N/A" FlightData at the top of find_cheapest_flight needs a stops value too.
# TODO 4: Work out the cheapest flight's number of stops and pass it into the FlightData you return.
#   Nudge: the course gives you len(flight["flights"]) - 1. Use cheapest_flight instead of flight.

# ==================== FlightData Class ====================

class FlightData:
    #This class is responsible for structuring the flight data.
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date, stops):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date
        self.stops = stops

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
            stops="N/A",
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
    nr_stops = len(cheapest_flight["flights"]) - 1
    return FlightData(
        price=price,
        origin_airport=origin,
        destination_airport=destination,
        out_date=out_date,
        return_date=return_date,
        stops=nr_stops
    )    