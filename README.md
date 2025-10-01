


# ✈️ Flight Deals Finder

This project uses the **Amadeus API** and **Google Sheets (via Sheety)** to track and notify users of the **lowest flight prices** over time.
Users can sign up via a Google Form ("Flight Club") and receive email alerts when better flight deals are found.

---

## 🚀 Features

* Fetches flight offers using **Amadeus API**
* Compares against stored lowest prices in **Google Sheets**
* Sends **email alerts** for new lowest deals
* Optional **Twilio SMS** integration
* Supports both **direct** and **connecting flights**
* Automatically checks flights every **2 weeks for 4 months**

---

## 🗂️ Project Structure

```
Flight-Deals/
├── main.py                # Entry point
├── data_manager.py        # Handles Google Sheets via Sheety API
├── flight_search.py       # Fetches flight data from Amadeus
├── flight_data.py         # Models flight offers
├── notification_manager.py# Sends email/SMS notifications
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/Flight-Deals.git
cd Flight-Deals
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Note: This project uses the Amadeus API sandbox environment, which returns test data for demonstration purposes.

Create a `.env` file (do **not** commit it):

```
EMAIL=your_email
EMAIL_APP_PASSWORD=your_app_password
TWILIO_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_FROM_NUMBER=+1234567890
TWILIO_TO_NUMBER=+0987654321
SHEETY_AUTH=your_sheety_basic_auth
SHEETY_PRICES_URL=https://api.sheety.co/your/prices
SHEETY_USERS_URL=https://api.sheety.co/your/users
AMADEUS_API=your_amadeus_api_key
AMADEUS_API_SECRET=your_amadeus_api_secret
```

### 4. Run the program

```bash
python main.py
```

---

## 📨 Switching to SMS Notifications

To send SMS instead of emails:

1. Replace calls to `send_emails()` with `send_message()` in `main.py`.
2. Update your Google Form and Sheet to collect phone numbers instead of emails.

---

## 🛠️ Future Improvements

* Add retry logic for failed API requests.
* Add scheduling (e.g., cron job) to automate every 2 weeks.
* Add user preferences for flight origin.

---

## 📄 License

MIT License



