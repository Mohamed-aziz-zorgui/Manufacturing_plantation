from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QListWidget, QListWidgetItem, QLabel,
                             QGroupBox, QLineEdit, QSpinBox, QFormLayout, QTextEdit,
                             QCheckBox, QProgressBar, QMessageBox)
from PySide6.QtCore import QTimer, QThread, Signal, Qt
from PySide6.QtGui import QFont, QIcon
import json
from datetime import datetime
from utils.email_scraper import EmailScraper


class EmailScrapingThread(QThread):
    """Background thread for email scraping to avoid UI freezing"""
    notifications_updated = Signal(list)
    scraping_progress = Signal(int)
    scraping_error = Signal(str)
    
    def __init__(self, email_scraper):
        super().__init__()
        self.email_scraper = email_scraper
        
    def run(self):
        try:
            notifications = self.email_scraper.scrape_notifications()
            self.notifications_updated.emit(notifications)
        except Exception as e:
            self.scraping_error.emit(str(e))


class NotificationsWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Notifications Center")
        self.setGeometry(200, 200, 800, 600)
        
        # Initialize email scraper
        self.email_scraper = EmailScraper()
        self.scraping_thread = None
        
        # Auto-refresh timer
        self.refresh_timer = QTimer()
        self.refresh_timer.timeout.connect(self.auto_refresh_notifications)
        
        self.notifications = []
        self.setup_ui()
        self.load_saved_notifications()
        
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Header section
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Notifications Center")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        main_layout.addLayout(header_layout)
        
        # Controls section
        controls_group = QGroupBox("Email Settings & Controls")
        controls_layout = QFormLayout()
        
        # Email configuration
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("your.email@gmail.com")
        self.password_edit = QLineEdit()
        self.password_edit.setEchoMode(QLineEdit.Password)
        self.password_edit.setPlaceholderText("App password or email password")
        
        # Server settings
        self.server_edit = QLineEdit()
        self.server_edit.setText("imap.gmail.com")
        self.port_spin = QSpinBox()
        self.port_spin.setRange(1, 65535)
        self.port_spin.setValue(993)
        
        # Auto-refresh settings
        self.auto_refresh_check = QCheckBox("Enable Auto-Refresh")
        self.refresh_interval_spin = QSpinBox()
        self.refresh_interval_spin.setRange(1, 60)
        self.refresh_interval_spin.setValue(10)
        self.refresh_interval_spin.setSuffix(" minutes")
        
        controls_layout.addRow("Email:", self.email_edit)
        controls_layout.addRow("Password:", self.password_edit)
        controls_layout.addRow("IMAP Server:", self.server_edit)
        controls_layout.addRow("Port:", self.port_spin)
        controls_layout.addRow("", self.auto_refresh_check)
        controls_layout.addRow("Refresh Interval:", self.refresh_interval_spin)
        
        controls_group.setLayout(controls_layout)
        main_layout.addWidget(controls_group)
        
        # Action buttons
        buttons_layout = QHBoxLayout()
        
        self.refresh_btn = QPushButton("Refresh Notifications")
        self.save_config_btn = QPushButton("Save Configuration")
        self.clear_notifications_btn = QPushButton("Clear All")
        
        buttons_layout.addWidget(self.refresh_btn)
        buttons_layout.addWidget(self.save_config_btn)
        buttons_layout.addWidget(self.clear_notifications_btn)
        buttons_layout.addStretch()
        
        main_layout.addLayout(buttons_layout)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)
        
        # Notifications list
        notifications_group = QGroupBox("Notifications")
        notifications_layout = QVBoxLayout()
        
        self.notifications_list = QListWidget()
        self.notifications_list.itemClicked.connect(self.show_notification_details)
        notifications_layout.addWidget(self.notifications_list)
        
        # Notification details
        self.details_text = QTextEdit()
        self.details_text.setMaximumHeight(150)
        self.details_text.setPlaceholderText("Select a notification to view details...")
        notifications_layout.addWidget(self.details_text)
        
        notifications_group.setLayout(notifications_layout)
        main_layout.addWidget(notifications_group)
        
        central_widget.setLayout(main_layout)
        
        # Connect signals
        self.refresh_btn.clicked.connect(self.refresh_notifications)
        self.save_config_btn.clicked.connect(self.save_configuration)
        self.clear_notifications_btn.clicked.connect(self.clear_notifications)
        self.auto_refresh_check.toggled.connect(self.toggle_auto_refresh)
        
        # Load saved configuration
        self.load_configuration()
        
    def refresh_notifications(self):
        """Refresh notifications from email"""
        if not self.email_edit.text() or not self.password_edit.text():
            QMessageBox.warning(self, "Missing Configuration", 
                              "Please enter your email and password first.")
            return
            
        # Update email scraper configuration
        self.email_scraper.configure(
            email=self.email_edit.text(),
            password=self.password_edit.text(),
            server=self.server_edit.text(),
            port=self.port_spin.value()
        )
        
        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.refresh_btn.setEnabled(False)
        
        # Start scraping in background thread
        self.scraping_thread = EmailScrapingThread(self.email_scraper)
        self.scraping_thread.notifications_updated.connect(self.update_notifications_list)
        self.scraping_thread.scraping_error.connect(self.handle_scraping_error)
        self.scraping_thread.finished.connect(self.scraping_finished)
        self.scraping_thread.start()
        
    def update_notifications_list(self, notifications):
        """Update the notifications list with new data"""
        self.notifications = notifications
        self.notifications_list.clear()
        
        for notification in notifications:
            item = QListWidgetItem()
            item_text = f"[{notification['timestamp']}] {notification['subject']}"
            if notification.get('priority') == 'high':
                item_text = "🔴 " + item_text
            elif notification.get('unread', True):
                item_text = "🔵 " + item_text
            else:
                item_text = "⚪ " + item_text
                
            item.setText(item_text)
            item.setData(Qt.UserRole, notification)
            self.notifications_list.addItem(item)
            
        # Save notifications
        self.save_notifications()
        
    def show_notification_details(self, item):
        """Show details of selected notification"""
        notification = item.data(Qt.UserRole)
        if notification:
            details = f"From: {notification['sender']}\n"
            details += f"Subject: {notification['subject']}\n"
            details += f"Date: {notification['timestamp']}\n"
            details += f"Priority: {notification.get('priority', 'normal')}\n\n"
            details += f"Preview:\n{notification['preview']}"
            
            self.details_text.setText(details)
            
    def handle_scraping_error(self, error_message):
        """Handle errors during email scraping"""
        QMessageBox.critical(self, "Email Scraping Error", 
                           f"Failed to scrape emails:\n{error_message}")
        
    def scraping_finished(self):
        """Clean up after scraping is finished"""
        self.progress_bar.setVisible(False)
        self.refresh_btn.setEnabled(True)
        
    def auto_refresh_notifications(self):
        """Auto-refresh notifications based on timer"""
        if self.email_edit.text() and self.password_edit.text():
            self.refresh_notifications()
            
    def toggle_auto_refresh(self, enabled):
        """Toggle auto-refresh functionality"""
        if enabled:
            interval_ms = self.refresh_interval_spin.value() * 60 * 1000
            self.refresh_timer.start(interval_ms)
        else:
            self.refresh_timer.stop()
            
    def save_configuration(self):
        """Save email configuration to file"""
        config = {
            'email': self.email_edit.text(),
            'password': self.password_edit.text(),  # Note: In production, encrypt this
            'server': self.server_edit.text(),
            'port': self.port_spin.value(),
            'auto_refresh': self.auto_refresh_check.isChecked(),
            'refresh_interval': self.refresh_interval_spin.value()
        }
        
        try:
            with open('notifications_config.json', 'w') as f:
                json.dump(config, f, indent=2)
            QMessageBox.information(self, "Configuration Saved", 
                                  "Email configuration saved successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Save Error", 
                               f"Failed to save configuration:\n{e}")
            
    def load_configuration(self):
        """Load saved email configuration"""
        try:
            with open('notifications_config.json', 'r') as f:
                config = json.load(f)
                
            self.email_edit.setText(config.get('email', ''))
            self.password_edit.setText(config.get('password', ''))
            self.server_edit.setText(config.get('server', 'imap.gmail.com'))
            self.port_spin.setValue(config.get('port', 993))
            self.auto_refresh_check.setChecked(config.get('auto_refresh', False))
            self.refresh_interval_spin.setValue(config.get('refresh_interval', 10))
            
            # Start auto-refresh if enabled
            if config.get('auto_refresh', False):
                self.toggle_auto_refresh(True)
                
        except FileNotFoundError:
            pass  # Configuration file doesn't exist yet
        except Exception as e:
            print(f"Error loading configuration: {e}")
            
    def save_notifications(self):
        """Save notifications to file"""
        try:
            with open('notifications_data.json', 'w') as f:
                json.dump(self.notifications, f, indent=2)
        except Exception as e:
            print(f"Error saving notifications: {e}")
            
    def load_saved_notifications(self):
        """Load previously saved notifications"""
        try:
            with open('notifications_data.json', 'r') as f:
                notifications = json.load(f)
            self.update_notifications_list(notifications)
        except FileNotFoundError:
            pass  # No saved notifications yet
        except Exception as e:
            print(f"Error loading saved notifications: {e}")
            
    def clear_notifications(self):
        """Clear all notifications"""
        reply = QMessageBox.question(self, "Clear Notifications", 
                                   "Are you sure you want to clear all notifications?",
                                   QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.notifications = []
            self.notifications_list.clear()
            self.details_text.clear()
            self.save_notifications()
            
    def closeEvent(self, event):
        """Handle window close event"""
        # Stop auto-refresh timer
        self.refresh_timer.stop()
        
        # Stop scraping thread if running
        if self.scraping_thread and self.scraping_thread.isRunning():
            self.scraping_thread.quit()
            self.scraping_thread.wait()
            
        event.accept()
