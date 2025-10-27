# Email Automation Script
```
 ██████╗ ██████╗ ██╗     ██████╗ ██╗   ██╗
██╔════╝██╔═████╗██║     ██╔══██╗╚██╗ ██╔╝
██║     ██║██╔██║██║     ██║  ██║ ╚████╔╝ 
██║     ████╔╝██║██║     ██║  ██║  ╚██╔╝  
╚██████╗╚██████╔╝███████╗██████╔╝   ██║   
 ╚═════╝ ╚═════╝ ╚══════╝╚═════╝    ╚═╝   
```
This Python script automates sending personalized emails to multiple recipients using Gmail SMTP.

## Required Files

1. `send_emails.py` - The main Python script
2. `send.json` - JSON file containing recipient data in the format:
```json
{
  "Sheet1": [
    {
      "Name": "Recipient Name",
      "Email": "recipient@email.com"
    }
    // ... more recipients
  ]
}
```
3. `content.txt` - Contains the email subject and content template
4. Your resume PDF file (named "Dhruval Mevada - Resume.pdf")
5. `.env` - Environment variables file (create this yourself, do not commit to Git)

## Setup

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file with your credentials:
```env
EMAIL=your.email@gmail.com
EMAIL_PASSWORD=your_app_password
SENDER_NAME=Your Name
```

Note: Never commit your `.env` file to Git! It's already in .gitignore.

## Usage

Run the script:
```bash
python send_emails.py
```

## Important Notes

- You need to enable "Less secure app access" or use App Passwords in your Gmail account
- Make sure your resume PDF file is in the same directory as the script
- The script uses Gmail's SMTP server
