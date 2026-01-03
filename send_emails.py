import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load data
data = pd.read_csv("emails.csv")

# Email credentials
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"

# Connect to server
server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
server.starttls()
server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

# Loop through rows
for index, row in data.iterrows():
    receiver = row["email"]
    name = row["name"]
    amount = row["amount"]

    # Create email
    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = receiver
    msg["Subject"] = "Payment Reminder"

    body = f"""
    Hi {name},

    This is a reminder that your pending amount is ₹{amount}.

    Regards,
    Your Company
    """

    msg.attach(MIMEText(body, "plain"))

    # Send email
    server.sendmail(EMAIL_ADDRESS, receiver, msg.as_string())
    print(f"Email sent to {receiver}")

server.quit()
