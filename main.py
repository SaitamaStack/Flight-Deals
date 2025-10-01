from flight_search import FlightSearch
from data_manager import DataManager
from notification_manager import NotificationManager

# Initialize data manager (loads env vars)
data_manager = DataManager()

# Get Amadeus token directly from data manager
amadeus_token = data_manager.get_amadeus_token()

# Initialize services
flight_search = FlightSearch(amadeus_token)
notification_manager = NotificationManager(
    email=data_manager.email,
    email_app_password=data_manager.email_app_password,
    twilio_sid=data_manager.twilio_sid,
    twilio_auth_token=data_manager.twilio_auth_token,
    from_number=data_manager.twilio_from_number,
    to_number=data_manager.twilio_to_number,
)

# Fetch sheet data and user emails
sheet_data = data_manager.get_data()
email_list = data_manager.get_customer_emails()

# Loop over each destination and check for price drops
for row in sheet_data:
    city = row["city"]
    iata = row["iataCode"]
    current_lowest = row["lowestPrice"]

    # Step 1: Check direct flights
    flight = flight_search.get_lowest_price("BOS", iata, is_direct=True)
    print(f"Checked direct {city}: {flight}")

    if flight and flight.price < current_lowest:
        data_manager.update_price(row["id"], flight.price)
        message = (
            f"Price drop alert! ✈️\n"
            f"{city} direct flight now ${flight.price}.\n"
            f"Departure: {flight.departure_date}.\n"
            f"Stops: {flight.stopovers}\n"
        )
        if flight.booking_url:
            message += f"{flight.booking_url}"
        notification_manager.send_emails(body=message, email_list=email_list)
        continue

    # Step 2: Check flights with stopovers
    flight = flight_search.get_lowest_price("BOS", iata, is_direct=False)
    print(f"Checked with stopovers {city}: {flight}")

    if flight and flight.price < current_lowest:
        data_manager.update_price(row["id"], flight.price)
        message = (
            f"Price drop alert! ✈️\n"
            f"{city} flight with {flight.stopovers} stop(s) now ${flight.price}.\n"
            f"Departure: {flight.departure_date}.\n"
        )
        if flight.booking_url:
            message += f"{flight.booking_url}"
        notification_manager.send_emails(body=message, email_list=email_list)




