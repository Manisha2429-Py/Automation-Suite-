import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email():
    sender = "youremail@gmail.com"
    password = "yourpassword"  # Use app password for Gmail
    receiver = input("Enter receiver email: ")

    message = MIMEMultipart("alternative")
    message["Subject"] = "Automation Report"
    message["From"] = sender
    message["To"] = receiver

    text = "Hi, this is an automated email from your Python Automation Suite!"
    message.attach(MIMEText(text, "plain"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.sendmail(sender, receiver, message.as_string())
        print("✅ Email sent successfully!")
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    send_email()