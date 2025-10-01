import os
import requests

class DataManager:
    """
    Handles interaction with Google Sheets via the Sheety API and manages API credentials.
    """

    def __init__(self):
        # Load environment variables for credentials and API URLs
        self.email = os.getenv('EMAIL')
        self.email_app_password = os.getenv('EMAIL_APP_PASSWORD')

        self.twilio_from_number = os.getenv('TWILIO_FROM_NUMBER')
        self.twilio_sid = os.getenv('TWILIO_SID')
        self.twilio_auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_to_number = os.getenv('TWILIO_TO_NUMBER')

        self.sheety_auth = os.getenv('SHEETY_AUTH')
        self.sheety_prices_url = os.getenv('SHEETY_PRICES_URL')
        self.sheety_users_url = os.getenv('SHEETY_USERS_URL')

        self.amadeus_api = os.getenv('AMADEUS_API')
        self.amadeus_api_secret = os.getenv('AMADEUS_API_SECRET')

        # Default authorization header for Sheety API
        self.headers = {'Authorization': f'Basic {self.sheety_auth}'}

    def get_data(self):
        """
        Fetches flight data (cities, IATA codes, lowest prices) from Google Sheet.
        """
        response = requests.get(self.sheety_prices_url, headers=self.headers)
        response.raise_for_status()
        return response.json()["prices"]

    def get_customer_emails(self):
        """
        Returns a list of user email addresses from the Sheety users sheet.
        """
        response = requests.get(self.sheety_users_url, headers=self.headers)
        response.raise_for_status()
        data = response.json()["users"]
        return [entry["email"] for entry in data]

    def update_price(self, row_id, price):
        """
        Updates the lowest price for a specific destination in the sheet.
        """
        update_url = f"{self.sheety_prices_url}/{row_id}"
        body = {"sheet1": {"lowestPrice": price}}
        response = requests.put(update_url, json=body, headers=self.headers)
        response.raise_for_status()

    def get_amadeus_token(self):
        """
        Authenticates with the Amadeus API and returns a bearer token.
        """
        url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        data = {
            "grant_type": "client_credentials",
            "client_id": self.amadeus_api,
            "client_secret": self.amadeus_api_secret
        }
        response = requests.post(url, data=data)
        response.raise_for_status()
        return response.json()["access_token"]
