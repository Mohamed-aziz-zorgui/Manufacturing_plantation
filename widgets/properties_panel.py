from PySide6.QtWidgets import (QWidget, QVBoxLayout, QPushButton, QLineEdit, 
                             QSpinBox, QGroupBox, QFormLayout)


class PropertiesPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.current_surface = None
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Background section
        bg_group = QGroupBox("Background")
        bg_layout = QVBoxLayout()
        
        self.upload_btn = QPushButton("Upload Background Image")
        bg_layout.addWidget(self.upload_btn)
        bg_group.setLayout(bg_layout)
        layout.addWidget(bg_group)
        
        # Add surfaces section
        surfaces_group = QGroupBox("Add Surfaces")
        surfaces_layout = QVBoxLayout()
        
        self.add_rect_btn = QPushButton("Add Rectangle")
        surfaces_layout.addWidget(self.add_rect_btn)
        surfaces_group.setLayout(surfaces_layout)
        layout.addWidget(surfaces_group)
        
        # Rectangle Properties section
        self.rect_props_group = QGroupBox("Surface Properties")
        rect_layout = QFormLayout()
        
        self.rect_label_edit = QLineEdit()
        self.rect_url_edit = QLineEdit()
        self.rect_width_spin = QSpinBox()
        self.rect_width_spin.setRange(10, 500)
        self.rect_height_spin = QSpinBox()
        self.rect_height_spin.setRange(10, 500)
        self.rect_delete_btn = QPushButton("Delete Surface")
        
        rect_layout.addRow("Label:", self.rect_label_edit)
        rect_layout.addRow("URL:", self.rect_url_edit)
        rect_layout.addRow("Width:", self.rect_width_spin)
        rect_layout.addRow("Height:", self.rect_height_spin)
        rect_layout.addRow("", self.rect_delete_btn)
        
        self.rect_props_group.setLayout(rect_layout)
        self.rect_props_group.setEnabled(False)
        layout.addWidget(self.rect_props_group)
        
        layout.addStretch()
        self.setLayout(layout)
    
        
        # Connect signals for Rectangle
        self.rect_label_edit.textChanged.connect(self.update_rect_label)
        self.rect_url_edit.textChanged.connect(self.update_rect_url)
        self.rect_width_spin.valueChanged.connect(self.update_rect_width)
        self.rect_height_spin.valueChanged.connect(self.update_rect_height)
        self.rect_delete_btn.clicked.connect(self.delete_surface)
    
    def set_surface(self, surface):
        self.current_surface = surface
        if surface:
            # Enable rectangle properties and populate them
            self.rect_props_group.setEnabled(True)
            
            # Populate rectangle properties
            self.rect_label_edit.setText(surface.label)
            self.rect_url_edit.setText(surface.url)
            self.rect_width_spin.setValue(surface.width)
            self.rect_height_spin.setValue(surface.height)
        else:
            # Disable property group when no surface is selected
            self.rect_props_group.setEnabled(False)
    
    # Rectangle property update methods
    def update_rect_label(self, text):
        if self.current_surface:
            self.current_surface.label = text
            self.current_surface.update()
            self.trigger_auto_save()
    
    def update_rect_url(self, text):
        if self.current_surface:
            self.current_surface.url = text
            self.trigger_auto_save()
    
    def update_rect_width(self, value):
        if self.current_surface:
            self.current_surface.width = value
            self.trigger_auto_save()
    
    def update_rect_height(self, value):
        if self.current_surface:
            self.current_surface.height = value
            self.trigger_auto_save()
    
    def trigger_auto_save(self):
        """Trigger auto-save when surface properties change"""
        # Find the main window and trigger auto-save
        parent = self.parent()
        while parent and not hasattr(parent, 'auto_save'):
            parent = parent.parent()
        
        if parent and hasattr(parent, 'auto_save'):
            parent.auto_save()
    
    def delete_surface(self):
        if self.current_surface:
            self.current_surface.scene().removeItem(self.current_surface)
            self.set_surface(None)
