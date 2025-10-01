class FlightData:
    """
    Represents a single flight offer and its key details.
    """

    airline_urls = {
        "AA": "https://www.aa.com",  # American Airlines
        "DL": "https://www.delta.com",  # Delta Air Lines
        "UA": "https://www.united.com",  # United Airlines
        "WN": "https://www.southwest.com",  # Southwest Airlines
        "B6": "https://www.jetblue.com",  # JetBlue
        "AS": "https://www.alaskaair.com",  # Alaska Airlines
        "F9": "https://www.flyfrontier.com",  # Frontier
        "NK": "https://www.spirit.com",  # Spirit
        "LH": "https://www.lufthansa.com",  # Lufthansa
        "AF": "https://www.airfrance.com",  # Air France
        "BA": "https://www.britishairways.com",  # British Airways
        "KL": "https://www.klm.com",  # KLM Royal Dutch Airlines
        "AC": "https://www.aircanada.com",  # Air Canada
        "QF": "https://www.qantas.com",  # Qantas
        "SQ": "https://www.singaporeair.com",  # Singapore Airlines
        "EK": "https://www.emirates.com",  # Emirates
        "QR": "https://www.qatarairways.com",  # Qatar Airways
        "EY": "https://www.etihad.com",  # Etihad Airways
        "CX": "https://www.cathaypacific.com",  # Cathay Pacific
        "NH": "https://www.ana.co.jp",  # All Nippon Airways
        "JL": "https://www.jal.co.jp",  # Japan Airlines
        "TK": "https://www.turkishairlines.com",  # Turkish Airlines
        "IB": "https://www.iberia.com",  # Iberia
        "AY": "https://www.finnair.com",  # Finnair
        "SK": "https://www.flysas.com",  # SAS
        "AZ": "https://www.ita-airways.com",  # ITA Airways
        "VA": "https://www.virginaustralia.com",  # Virgin Australia
        "VS": "https://www.virginatlantic.com",  # Virgin Atlantic
        "AI": "https://www.airindia.com",  # Air India
    }

    def __init__(self, price, origin, destination, departure_date, stopovers=0, airline=None):
        self.price = price
        self.origin = origin
        self.destination = destination
        self.departure_date = departure_date
        self.stopovers = stopovers
        self.airline = airline

    @property
    def booking_url(self):
        """
        Returns the airline's booking site if available.
        """
        if self.airline and self.airline in self.airline_urls:
            return self.airline_urls[self.airline]
        return None

    def __repr__(self):
        return (
            f"<Flight {self.origin} → {self.destination} | "
            f"{self.stopovers} stop(s) | "
            f"{self.airline or 'Unknown Airline'} | "
            f"{self.departure_date} | ${self.price}>"
        )
