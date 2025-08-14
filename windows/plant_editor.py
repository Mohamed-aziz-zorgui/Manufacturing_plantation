from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFileDialog, QPushButton, QMessageBox
from PySide6.QtCore import QTimer

from widgets.plant_canvas import PlantCanvas
from widgets.properties_panel import PropertiesPanel
from windows.notifications_window import NotificationsWindow


class PlantEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Plant Layout Editor")
        self.setGeometry(100, 100, 1200, 800)
        
        # Initialize notifications window
        self.notifications_window = None
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout()
        
        # Top toolbar for global save/load
        toolbar_layout = QHBoxLayout()
        
        self.save_all_btn = QPushButton("Save All")
        self.load_all_btn = QPushButton("Load All")
        self.auto_save_btn = QPushButton("Auto-Save: OFF")
        self.notifications_btn = QPushButton("Notifications")
        self.auto_save_enabled = False
        
        toolbar_layout.addWidget(self.save_all_btn)
        toolbar_layout.addWidget(self.load_all_btn)
        toolbar_layout.addWidget(self.auto_save_btn)
        toolbar_layout.addWidget(self.notifications_btn)
        toolbar_layout.addStretch()
        
        main_layout.addLayout(toolbar_layout)
        
        # Content layout
        content_layout = QHBoxLayout()
        
        # Properties panel
        self.properties_panel = PropertiesPanel()
        self.properties_panel.setMaximumWidth(300)
        content_layout.addWidget(self.properties_panel)
        
        # Canvas
        self.canvas = PlantCanvas()
        content_layout.addWidget(self.canvas, 1)
        
        main_layout.addLayout(content_layout)
        central_widget.setLayout(main_layout)
        
        # Connect signals
        self.properties_panel.upload_btn.clicked.connect(self.upload_background)
        self.properties_panel.add_rect_btn.clicked.connect(self.add_surface)
        self.canvas.surface_selected.connect(self.properties_panel.set_surface)
        
        # Connect save/load signals
        self.save_all_btn.clicked.connect(self.save_all)
        self.load_all_btn.clicked.connect(self.load_all)
        self.auto_save_btn.clicked.connect(self.toggle_auto_save)
        self.notifications_btn.clicked.connect(self.open_notifications)
        
        # Auto-save timer
        self.auto_save_timer = QTimer()
        self.auto_save_timer.timeout.connect(self.auto_save)
        
        # Load previous session on startup
        self.load_all()
        
        # Status bar
        self.statusBar().showMessage("Ready - Use Save All to persist your work")
    
    def upload_background(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Background Image", "", 
            "Image Files (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        if file_path:
            self.canvas.set_background_image(file_path)
    
    def add_surface(self):
        surface = self.canvas.add_surface()
        self.properties_panel.set_surface(surface)
    
    def save_all(self):
        """Save the entire canvas state"""
        if self.canvas.save_canvas():
            self.statusBar().showMessage("All changes saved successfully!")
            QMessageBox.information(self, "Success", "All changes saved successfully!")
        else:
            self.statusBar().showMessage("Failed to save changes!")
            QMessageBox.warning(self, "Error", "Failed to save changes!")
    
    def load_all(self):
        """Load the entire canvas state"""
        if self.canvas.load_canvas():
            self.statusBar().showMessage("Previous session loaded successfully!")
            QMessageBox.information(self, "Success", "Previous session loaded successfully!")
        else:
            # No previous session to load, this is normal for first run
            self.statusBar().showMessage("No previous session found - starting fresh")
    
    def toggle_auto_save(self):
        """Toggle auto-save functionality"""
        self.auto_save_enabled = not self.auto_save_enabled
        if self.auto_save_enabled:
            self.auto_save_btn.setText("Auto-Save: ON")
            self.auto_save_timer.start(30000)  # Auto-save every 30 seconds
        else:
            self.auto_save_btn.setText("Auto-Save: OFF")
            self.auto_save_timer.stop()
    
    def auto_save(self):
        """Auto-save the canvas"""
        if self.auto_save_enabled:
            if self.canvas.auto_save():
                self.statusBar().showMessage("Auto-saved successfully", 2000)  # Show for 2 seconds
            else:
                self.statusBar().showMessage("Auto-save failed", 2000)
                
    def open_notifications(self):
        """Open the notifications window"""
        if self.notifications_window is None:
            self.notifications_window = NotificationsWindow()
        
        # Show and bring to front
        self.notifications_window.show()
        self.notifications_window.raise_()
        self.notifications_window.activateWindow()
