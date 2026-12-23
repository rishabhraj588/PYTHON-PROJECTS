#Send Emails in Bulk From CSV File
import csv
import smtplib
from email.message import EmailMessage


def get_credentials(filepath):
    """Read Gmail credentials from a text file."""
    with open(filepath, "r", encoding="utf-8") as f:
        email_address = f.readline().strip()
        email_pass = f.readline().strip()

    return email_address, email_pass


def login(email_address, email_pass, server):
    """Connect and log in to Gmail SMTP."""
    server.ehlo()
    server.starttls()
    server.ehlo()

    server.login(email_address, email_pass)
    print("Login successful!")


def send_mail():
    # Gmail SMTP configuration
    smtp_server = "smtp.gmail.com"
    smtp_port = 587

    # Read login credentials
    email_address, email_pass = get_credentials("credentials.txt")

    # Email details
    subject = "Welcome to Python"

    body = """Python is an interpreted, high-level,
general-purpose programming language.

Created by Guido van Rossum and first released in 1991,
Python's design philosophy emphasizes code readability
with its notable use of significant whitespace.
"""

    # Create email message
    message = EmailMessage()
    message["From"] = email_address
    message["Subject"] = subject
    message.set_content(body)

    # Connect to SMTP server
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()

            # Login
            server.login(email_address, email_pass)
            print("Login successful!")

            # Read email addresses from CSV
            with open("emails.csv", "r", newline="", encoding="utf-8") as csvfile:
                reader = csv.reader(csvfile)

                for row in reader:
                    if not row:
                        continue

                    recipient = row[0].strip()

                    if not recipient or "@" not in recipient:
                        print(f"Skipping invalid email: {recipient}")
                        continue

                    # Create a separate message for each recipient
                    email_message = EmailMessage()
                    email_message["From"] = email_address
                    email_message["To"] = recipient
                    email_message["Subject"] = subject
                    email_message.set_content(body)

                    server.send_message(email_message)

                    print(f"Email sent to: {recipient}")

        print("All emails processed!")

    except (smtplib.SMTPException, OSError) as error:
        print(f"Email sending failed: {error}")


if __name__ == "__main__":
    send_mail()
