from PySide6.QtWidgets import QGraphicsView, QGraphicsScene, QGraphicsPixmapItem
from PySide6.QtCore import Signal
from PySide6.QtGui import QPainter, QPixmap
import json
import os

from models.interactive_surface import InteractiveSurface


class PlantCanvas(QGraphicsView):
    surface_selected = Signal(object)
    
    def __init__(self):
        super().__init__()
        self.scene = QGraphicsScene()
        self.setScene(self.scene)
        self.scene.surface_selected = self.surface_selected
        
        # Scene setup
        self.setRenderHint(QPainter.Antialiasing)
        self.setDragMode(QGraphicsView.RubberBandDrag)
        self.setMinimumSize(800, 600)
        
        # Background
        self.background_item = None
        self.background_path = None
        
        # Storage file path
        self.storage_file = "plant_layout.json"
        
    def set_background_image(self, image_path):
        self.background_path = image_path
        pixmap = QPixmap(image_path)
        if not pixmap.isNull():
            # Remove old background
            if self.background_item:
                self.scene.removeItem(self.background_item)
            
            # Add new background
            self.background_item = QGraphicsPixmapItem(pixmap)
            self.background_item.setZValue(-1)  # Behind other items
            self.scene.addItem(self.background_item)
            
            # Adjust scene size
            self.scene.setSceneRect(pixmap.rect())
    
    def add_surface(self):
        surface = InteractiveSurface()
        surface.setPos(100, 100)  # Default position
        self.scene.addItem(surface)
        return surface
    
    def mousePressEvent(self, event):
        # Deselect all surfaces when clicking on empty space
        if not self.itemAt(event.pos()):
            for item in self.scene.items():
                if isinstance(item, InteractiveSurface):
                    item.is_selected = False
                    item.update()
            # Notify properties panel that no surface is selected
            self.surface_selected.emit(None)
        super().mousePressEvent(event)
    
    def save_canvas(self):
        """Save the entire canvas state to JSON file"""
        canvas_data = {
            'background_path': self.background_path,
            'surfaces': []
        }
        
        # Save all surfaces
        for item in self.scene.items():
            if isinstance(item, InteractiveSurface):
                canvas_data['surfaces'].append(item.to_dict())
        
        # Save to file
        try:
            with open(self.storage_file, 'w') as f:
                json.dump(canvas_data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving canvas: {e}")
            return False
    
    def load_canvas(self):
        """Load the entire canvas state from JSON file"""
        if not os.path.exists(self.storage_file):
            return False
        
        try:
            with open(self.storage_file, 'r') as f:
                canvas_data = json.load(f)
            
            # Clear existing items
            self.scene.clear()
            self.background_item = None
            
            # Load background
            if canvas_data.get('background_path') and os.path.exists(canvas_data['background_path']):
                self.set_background_image(canvas_data['background_path'])
            
            # Load surfaces
            for surface_data in canvas_data.get('surfaces', []):
                surface = InteractiveSurface.from_dict(surface_data)
                self.scene.addItem(surface)
            
            return True
        except Exception as e:
            print(f"Error loading canvas: {e}")
            return False
    
    def auto_save(self):
        """Auto-save the canvas (called periodically or on changes)"""
        return self.save_canvas()
