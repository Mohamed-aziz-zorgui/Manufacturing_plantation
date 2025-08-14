"""
Email Scraping Setup Guide for Notifications Window

This guide explains how to set up email scraping for the notifications system.

## Prerequisites

1. Install required Python packages:
   ```
   pip install PySide6
   ```

## Email Provider Setup

### For Gmail:
1. Enable 2-factor authentication on your Google account
2. Generate an "App Password":
   - Go to Google Account settings
   - Security → 2-step verification → App passwords
   - Generate a new app password for "Mail"
   - Use this app password (not your regular password) in the notifications window

### For Other Email Providers:
- Outlook/Hotmail: outlook.office365.com, port 993
- Yahoo: imap.mail.yahoo.com, port 993
- Custom/Corporate: Contact your IT department for IMAP settings

## Configuration

1. Open the Plant Layout Editor
2. Click the "Notifications" button in the toolbar
3. In the Email Settings section, enter:
   - Your email address
   - Your app password (for Gmail) or regular password
   - IMAP server (default: imap.gmail.com)
   - Port (default: 993)
4. Click "Save Configuration" to store your settings

## Features

### Automatic Notification Detection
The system automatically identifies notification emails based on:
- Sender patterns (no-reply, automated, system emails)
- Subject keywords (notification, alert, reminder, etc.)
- Email headers indicating automated messages

### Priority Classification
Emails are classified as:
- 🔴 High Priority: Urgent keywords, high importance headers
- 🔵 Normal Priority: Regular notifications
- ⚪ Read: Previously processed notifications

### Auto-Refresh
- Enable auto-refresh to automatically check for new notifications
- Set refresh interval (1-60 minutes)
- Runs in background without blocking the UI

## Troubleshooting

### Common Issues:

1. **"Authentication failed"**
   - For Gmail: Make sure you're using an App Password, not your regular password
   - For other providers: Verify username/password and enable IMAP access

2. **"Connection timeout"**
   - Check your internet connection
   - Verify IMAP server and port settings
   - Some corporate networks block IMAP connections

3. **"No notifications found"**
   - The system only shows emails from the last 7 days by default
   - Only unread emails are processed (to avoid duplicates)
   - Check if your email provider has notifications in the inbox

### Security Notes:
- Email passwords are stored locally in notifications_config.json
- For production use, consider encrypting stored passwords
- App passwords are more secure than regular passwords for automated access

## Customization

You can modify the email scraping behavior by editing:
- `utils/email_scraper.py`: Core scraping logic
- `windows/notifications_window.py`: UI and workflow
- Notification detection keywords in `is_notification_email()` method
- Priority classification in `determine_priority()` method

## File Locations

- Configuration: `notifications_config.json`
- Saved notifications: `notifications_data.json`
- Email scraper: `utils/email_scraper.py`
- Notifications window: `windows/notifications_window.py`
"""

# Example usage of the EmailScraper class
if __name__ == "__main__":
    from utils.email_scraper import EmailScraper
    
    # Create scraper instance
    scraper = EmailScraper()
    
    # Configure (replace with your actual credentials)
    scraper.configure(
        email="your.email@gmail.com",
        password="your_app_password",
        server="imap.gmail.com",
        port=993
    )
    
    # Test connection
    success, message = scraper.test_connection()
    print(f"Connection test: {message}")
    
    if success:
        # Scrape notifications
        try:
            notifications = scraper.scrape_notifications(days_back=3)
            print(f"\nFound {len(notifications)} notifications:")
            
            for notification in notifications[:5]:  # Show first 5
                print(f"- [{notification['timestamp']}] {notification['subject']}")
                print(f"  From: {notification['sender']}")
                print(f"  Priority: {notification['priority']}")
                print(f"  Preview: {notification['preview'][:100]}...")
                print()
                
        except Exception as e:
            print(f"Error scraping emails: {e}")
