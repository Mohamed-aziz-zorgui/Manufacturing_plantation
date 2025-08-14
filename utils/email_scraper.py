import imaplib
import email
from email.header import decode_header
import re
from datetime import datetime, timedelta
import ssl


class EmailScraper:
    """Email scraper for fetching notifications from email accounts"""
    
    def __init__(self):
        self.email_address = ""
        self.password = ""
        self.imap_server = "imap.gmail.com"
        self.port = 993
        self.mail = None
        
    def configure(self, email, password, server="imap.gmail.com", port=993):
        """Configure email connection settings"""
        self.email_address = email
        self.password = password
        self.imap_server = server
        self.port = port
        
    def connect(self):
        """Connect to email server"""
        try:
            # Create SSL context
            context = ssl.create_default_context()
            
            # Connect to server
            self.mail = imaplib.IMAP4_SSL(self.imap_server, self.port, ssl_context=context)
            self.mail.login(self.email_address, self.password)
            return True
        except Exception as e:
            raise Exception(f"Failed to connect to email server: {e}")
            
    def disconnect(self):
        """Disconnect from email server"""
        if self.mail:
            try:
                self.mail.close()
                self.mail.logout()
            except:
                pass
            
    def decode_mime_words(self, s):
        """Decode MIME encoded words in email headers"""
        if not s:
            return ""
        decoded_parts = decode_header(s)
        decoded_string = ""
        for part, encoding in decoded_parts:
            if isinstance(part, bytes):
                if encoding:
                    decoded_string += part.decode(encoding, errors='ignore')
                else:
                    decoded_string += part.decode('utf-8', errors='ignore')
            else:
                decoded_string += part
        return decoded_string
        
    def extract_text_from_email(self, msg):
        """Extract text content from email message"""
        text_content = ""
        
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                if content_type == "text/plain":
                    try:
                        charset = part.get_content_charset() or 'utf-8'
                        text_content = part.get_payload(decode=True).decode(charset, errors='ignore')
                        break
                    except:
                        continue
        else:
            content_type = msg.get_content_type()
            if content_type == "text/plain":
                try:
                    charset = msg.get_content_charset() or 'utf-8'
                    text_content = msg.get_payload(decode=True).decode(charset, errors='ignore')
                except:
                    text_content = ""
                    
        # Clean up text and create preview
        if text_content:
            # Remove excessive whitespace and newlines
            text_content = re.sub(r'\n\s*\n', '\n\n', text_content)
            text_content = re.sub(r' +', ' ', text_content)
            # Return first 200 characters as preview
            return text_content[:200] + "..." if len(text_content) > 200 else text_content
        
        return "No text content available"
        
    def determine_priority(self, msg):
        """Determine email priority based on headers and content"""
        priority = "normal"
        
        # Check priority headers
        x_priority = msg.get("X-Priority", "")
        importance = msg.get("Importance", "")
        
        if x_priority in ["1", "2"] or importance.lower() == "high":
            priority = "high"
        elif x_priority in ["4", "5"] or importance.lower() == "low":
            priority = "low"
            
        # Check for urgent keywords in subject
        subject = self.decode_mime_words(msg.get("Subject", ""))
        urgent_keywords = ["urgent", "asap", "emergency", "critical", "immediate"]
        
        if any(keyword in subject.lower() for keyword in urgent_keywords):
            priority = "high"
            
        return priority
        
    def is_notification_email(self, msg):
        """Check if email is likely a notification (automated email)"""
        sender = self.decode_mime_words(msg.get("From", ""))
        subject = self.decode_mime_words(msg.get("Subject", ""))
        
        # Common notification keywords and senders
        notification_keywords = [
            "notification", "alert", "reminder", "update", "report",
            "no-reply", "noreply", "automated", "system", "admin",
            "support", "service", "security", "backup", "monitor"
        ]
        
        # Check if sender or subject contains notification keywords
        sender_lower = sender.lower()
        subject_lower = subject.lower()
        
        for keyword in notification_keywords:
            if keyword in sender_lower or keyword in subject_lower:
                return True
                
        # Check for automated email patterns
        if "do-not-reply" in sender_lower or "@noreply" in sender_lower:
            return True
            
        return False
        
    def scrape_notifications(self, days_back=7, include_all_emails=False):
        """Scrape email notifications from the last few days"""
        notifications = []
        
        try:
            # Connect to email server
            self.connect()
            
            # Select inbox
            self.mail.select("inbox")
            
            # Calculate date range
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days_back)
            
            # Search for recent emails
            date_criterion = start_date.strftime("%d-%b-%Y")
            search_criteria = f'(SINCE "{date_criterion}")'
            
            # If we want only unread emails (common for notifications)
            if not include_all_emails:
                search_criteria = f'({search_criteria} UNSEEN)'
                
            status, message_ids = self.mail.search(None, search_criteria)
            
            if status != "OK":
                raise Exception("Failed to search emails")
                
            # Process each email
            email_ids = message_ids[0].split()
            
            for email_id in email_ids[-50:]:  # Limit to last 50 emails
                try:
                    # Fetch email
                    status, msg_data = self.mail.fetch(email_id, "(RFC822)")
                    
                    if status != "OK":
                        continue
                        
                    # Parse email
                    msg = email.message_from_bytes(msg_data[0][1])
                    
                    # Extract email information
                    sender = self.decode_mime_words(msg.get("From", ""))
                    subject = self.decode_mime_words(msg.get("Subject", ""))
                    date_str = msg.get("Date", "")
                    
                    # Parse date
                    try:
                        email_date = email.utils.parsedate_to_datetime(date_str)
                        timestamp = email_date.strftime("%Y-%m-%d %H:%M:%S")
                    except:
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Check if this is a notification email (or include all if requested)
                    if include_all_emails or self.is_notification_email(msg):
                        # Extract text content
                        preview = self.extract_text_from_email(msg)
                        
                        # Determine priority
                        priority = self.determine_priority(msg)
                        
                        # Check if email is unread
                        unread = "UNSEEN" in search_criteria
                        
                        notification = {
                            "id": email_id.decode(),
                            "sender": sender,
                            "subject": subject,
                            "timestamp": timestamp,
                            "preview": preview,
                            "priority": priority,
                            "unread": unread,
                            "email_date": date_str
                        }
                        
                        notifications.append(notification)
                        
                except Exception as e:
                    print(f"Error processing email {email_id}: {e}")
                    continue
                    
        except Exception as e:
            raise Exception(f"Email scraping failed: {e}")
        finally:
            self.disconnect()
            
        # Sort notifications by date (newest first)
        notifications.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return notifications
        
    def test_connection(self):
        """Test email connection without scraping"""
        try:
            self.connect()
            self.mail.select("inbox")
            status, count = self.mail.search(None, "ALL")
            if status == "OK":
                email_count = len(count[0].split()) if count[0] else 0
                self.disconnect()
                return True, f"Connection successful. Found {email_count} emails in inbox."
            else:
                self.disconnect()
                return False, "Failed to access inbox"
        except Exception as e:
            return False, str(e)
            
    def get_folder_list(self):
        """Get list of available email folders"""
        try:
            self.connect()
            status, folders = self.mail.list()
            if status == "OK":
                folder_list = []
                for folder in folders:
                    folder_name = folder.decode().split('"')[3] if '"' in folder.decode() else folder.decode()
                    folder_list.append(folder_name)
                self.disconnect()
                return folder_list
            else:
                self.disconnect()
                return []
        except Exception as e:
            return []
