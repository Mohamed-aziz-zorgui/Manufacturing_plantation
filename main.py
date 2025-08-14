import sys
from PySide6.QtWidgets import QApplication

from windows.plant_editor import PlantEditor


def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show main window
    editor = PlantEditor()
    editor.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
