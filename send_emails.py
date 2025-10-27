import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.header import Header
from email.utils import formatdate, formataddr
import os
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_emails():
    # Email configuration from environment variables
    sender_email = os.getenv("EMAIL")
    sender_password = os.getenv("EMAIL_PASSWORD")
    sender_name = os.getenv("SENDER_NAME")
    
    # Read recipient data from JSON file
    try:
        with open('send.json', 'r') as f:
            data = json.load(f)
            recipients = data['Sheet1']
    except Exception as e:
        print(f"Error reading JSON file: {str(e)}")
        return

    # Email content template
    def get_email_body(name):
        return f"""<html>
<body>
# your content here
</html>"""

    try:
        # Connect to Gmail SMTP server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        
        # Login to Gmail
        server.login(sender_email, sender_password)
        
        # Send email to each recipient individually
        for recipient in recipients:
            # Create message for each recipient
            message = MIMEMultipart()
            
            # Set proper headers
            message['From'] = formataddr((sender_name, sender_email))
            message['To'] = recipient['Email']
            message['Subject'] = "Job Application: Dhruval Mevada ( UI/UX designer )"
            message['Date'] = formatdate(localtime=True)
            message['Message-ID'] = f"<{os.urandom(16).hex()}@gmail.com>"
            message['Reply-To'] = "work.dhruvalmevada@gmail.com"
            message['X-Mailer'] = "Python/3.x"
            message['MIME-Version'] = "1.0"
            
            # Add personalized body to email
            html_content = get_email_body(recipient['Name'])
            message.attach(MIMEText(html_content, 'html', 'utf-8'))
            
            # Attach resume PDF
            resume_path = "Dhruval Mevada - Resume.pdf"
            if os.path.exists(resume_path):
                with open(resume_path, 'rb') as f:
                    pdf_attachment = MIMEApplication(f.read(), _subtype='pdf')
                    pdf_attachment.add_header('Content-Disposition', 'attachment', filename='Dhruval_Mevada_Resume.pdf')
                    message.attach(pdf_attachment)
            else:
                print(f"Warning: Resume file '{resume_path}' not found!")
            
            # Send email
            server.send_message(message)
            print(f"Email sent successfully to {recipient['Name']} ({recipient['Email']})!")
        
        # Close the server connection
        server.quit()
        print("All emails sent successfully!")
        
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    send_emails() 