import requests
from datetime import datetime, timedelta
from flight_data import FlightData
import time

class FlightSearch:
    """
    Handles searching flight offers from the Amadeus API.
    """

    BASE_URL = "https://test.api.amadeus.com/v2/shopping/flight-offers"

    def __init__(self, token):
        self.headers = {"Authorization": f"Bearer {token}"}

    def get_lowest_price(self, origin, destination, is_direct=True):
        """
        Search for the lowest flight price between two airports.

        Parameters:
        - origin: IATA code (e.g., 'BOS')
        - destination: IATA code
        - is_direct: whether to search only direct flights

        Returns:
        - FlightData object for the lowest offer, or None if none found
        """
        lowest_offer = None
        lowest_price = None
        date = datetime.now()

        # Search every 2 weeks up to 4 months ahead
        for _ in range(8):
            params = {
                "originLocationCode": origin,
                "destinationLocationCode": destination,
                "departureDate": date.strftime('%Y-%m-%d'),
                "adults": 1,
                "nonStop": is_direct,
                "currencyCode": "USD",
                "max": 3,
                "sort": "price"
            }

            response = requests.get(self.BASE_URL, headers=self.headers, params=params, timeout=20)
            if response.status_code != 200:
                date += timedelta(days=14)
                continue

            data = response.json().get("data", [])
            for offer in data:
                itinerary = offer["itineraries"][0]
                segments = itinerary["segments"]
                stopovers = len(segments) - 1
                price = float(offer["price"]["total"])

                airline_codes = offer.get("validatingAirlineCodes", [])
                airline = airline_codes[0] if airline_codes else None

                if lowest_price is None or price < lowest_price:
                    lowest_price = price
                    lowest_offer = FlightData(
                        price=price,
                        origin=origin,
                        destination=destination,
                        departure_date=date.strftime('%Y-%m-%d'),
                        stopovers=stopovers,
                        airline=airline
                    )

            date += timedelta(days=14)
            time.sleep(1)
        return lowest_offer




