import imaplib
import smtplib
from email.mime.text import MIMEText
from crewai.tools import tool

class EmailTools:
    @tool("Read Emails")
    def read_emails(imap_server: str, email: str, password: str) -> str:
        """Read recent emails from inbox"""
        try:
            mail = imaplib.IMAP4_SSL(imap_server)
            mail.login(email, password)
            mail.select('inbox')

            status, messages = mail.search(None, 'ALL')
            email_ids = messages[0].split()[-5:]  # Last 5 emails

            emails = []
            for email_id in email_ids:
                status, msg_data = mail.fetch(email_id, '(RFC822)')
                emails.append(f"Email {email_id}: {msg_data[0][1][:200]}...")

            mail.close()
            mail.logout()
            return "\n".join(emails)
        except Exception as e:
            return f"Error reading emails: {str(e)}"

    @tool("Send Email")
    def send_email(smtp_server: str, sender: str, password: str, recipient: str, subject: str, body: str) -> str:
        """Send an email"""
        try:
            msg = MIMEText(body)
            msg['Subject'] = subject
            msg['From'] = sender
            msg['To'] = recipient

            server = smtplib.SMTP_SSL(smtp_server)
            server.login(sender, password)
            server.sendmail(sender, recipient, msg.as_string())
            server.quit()

            return "Email sent successfully"
        except Exception as e:
            return f"Error sending email: {str(e)}"

    @tool("Summarize Emails")
    def summarize_emails(emails: str) -> str:
        """Summarize email content"""
        # This would use LLM to summarize
        return f"Summary of {len(emails.split())} emails"