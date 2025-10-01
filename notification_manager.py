from twilio.rest import Client
import smtplib

class NotificationManager:
    """
    Handles sending notifications via email or SMS.
    """

    def __init__(self, email, email_app_password, twilio_sid, twilio_auth_token, from_number, to_number):
        self.email = email
        self.email_app_password = email_app_password
        self.from_number = from_number
        self.to_number = to_number
        self.client = Client(twilio_sid, twilio_auth_token)

    def send_message(self, body):
        """
        Sends an SMS message using Twilio.
        """
        message = self.client.messages.create(
            body=body,
            from_=self.from_number,
            to=self.to_number
        )
        print(f"✅ Message sent: {message.sid}")

    def send_emails(self, body, email_list):
        """
        Sends plain-text UTF-8 emails to all users in email_list.
        """
        with smtplib.SMTP('smtp.gmail.com', port=587) as connection:
            connection.starttls()
            connection.login(user=self.email, password=self.email_app_password)
            for email in email_list:
                msg = (
                    "Subject: Flight Club!\n"
                    "Content-Type: text/plain; charset=utf-8\n"
                    "Content-Transfer-Encoding: 8bit\n\n"
                    f"{body}"
                )
                try:
                    connection.sendmail(
                        from_addr=self.email,
                        to_addrs=email,
                        msg=msg.encode("utf-8")
                    )
                    print(f"📧 Email sent to {email}")
                except Exception as e:
                    print(f"❌ Failed to send email to {email}: {e}")


