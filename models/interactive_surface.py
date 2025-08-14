import webbrowser
import uuid
from PySide6.QtWidgets import QGraphicsItem
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPainter, QPen, QBrush, QColor


class InteractiveSurface(QGraphicsItem):
    def __init__(self, width=120, height=80, url="", label="Surface"):
        super().__init__()
        self.id = str(uuid.uuid4())  # Unique identifier for each surface
        self.surface_type = "rectangle"  # Only rectangles are supported
        self._width = width
        self._height = height
        self.url = url
        self.label = label
        # Dark red color for better border visibility
        self.color = QColor(139, 0, 0)  # Dark red color
        
        self.is_selected = False
        self.is_hovered = False
        
        # Make item interactive
        self.setFlag(QGraphicsItem.ItemIsMovable, True)
        self.setFlag(QGraphicsItem.ItemIsSelectable, True)
        self.setFlag(QGraphicsItem.ItemSendsGeometryChanges, True)
        self.setAcceptHoverEvents(True)
    
    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        self.prepareGeometryChange()
        self._width = value
    
    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        self.prepareGeometryChange()
        self._height = value
    
    def to_dict(self):
        """Convert surface to dictionary for saving"""
        return {
            'id': self.id,
            'surface_type': self.surface_type,
            'width': self.width,
            'height': self.height,
            'url': self.url,
            'label': self.label,
            'color': {
                'red': self.color.red(),
                'green': self.color.green(),
                'blue': self.color.blue(),
                'alpha': self.color.alpha()
            },
            'position': {
                'x': self.pos().x(),
                'y': self.pos().y()
            }
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create surface from dictionary data"""
        surface = cls(
            width=data['width'],
            height=data['height'],
            url=data['url'],
            label=data['label']
        )
        surface.id = data['id']
        surface.color = QColor(
            data['color']['red'],
            data['color']['green'],
            data['color']['blue'],
            data['color']['alpha']
        )
        surface.setPos(data['position']['x'], data['position']['y'])
        return surface
    
    def boundingRect(self):
        return QRectF(0, 0, self._width, self._height)
    
    def paint(self, painter, option, widget):
        # Set up painter
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Determine fill and border colors based on state
        if self.is_hovered:
            # Greenish fill when hovered, but keep original border color
            fill_color = QColor(144, 238, 144, 100)  # Light green with transparency
            painter.setBrush(QBrush(fill_color))
        else:
            # No fill when not hovered
            painter.setBrush(QBrush(Qt.NoBrush))
        
        # Border color stays the same regardless of hover state
        if self.is_selected:
            border_color = QColor(0, 0, 255)  # Blue when selected
        else:
            border_color = QColor(self.color)  # Default color
            
        painter.setPen(QPen(border_color, 2))
        
        # Draw rectangle 
        painter.drawRect(self.boundingRect())
        
        # Draw label
        painter.setPen(QPen(QColor(0, 0, 0)))
        painter.drawText(self.boundingRect(), Qt.AlignCenter, self.label)
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            # Deselect all other surfaces first
            if self.scene():
                for item in self.scene().items():
                    if isinstance(item, InteractiveSurface) and item != self:
                        item.is_selected = False
                        item.update()
            
            # Select this surface
            self.is_selected = True
            self.scene().surface_selected.emit(self)
        super().mousePressEvent(event)
    
    def itemChange(self, change, value):
        """Called when item properties change (including position)"""
        if change == QGraphicsItem.ItemPositionChange:
            # Trigger auto-save when surface is moved
            self.trigger_auto_save()
        return super().itemChange(change, value)
    
    def trigger_auto_save(self):
        """Trigger auto-save when surface changes"""
        # Find the main window and trigger auto-save
        if self.scene():
            view = self.scene().views()[0] if self.scene().views() else None
            if view:
                parent = view.parent()
                while parent and not hasattr(parent, 'auto_save'):
                    parent = parent.parent()
                
                if parent and hasattr(parent, 'auto_save'):
                    parent.auto_save()
    
    def mouseDoubleClickEvent(self, event):
        """Double click to open the associated URL"""
        if self.url:
            webbrowser.open(self.url)
    
    def hoverEnterEvent(self, event):
        self.is_hovered = True
        self.update()
        super().hoverEnterEvent(event)
    
    def hoverLeaveEvent(self, event):
        self.is_hovered = False
        self.update()
        super().hoverLeaveEvent(event)
