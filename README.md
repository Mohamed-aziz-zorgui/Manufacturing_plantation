# Plant Watch - Manufacturing Plant Layout Editor

A PySide6-based application for creating and editing manufacturing plant layouts with interactive surfaces.

## Project Structure

The application has been refactored into a clean, modular structure:

```
Manufacturing_plantation/
├── models/
│   ├── __init__.py
│   └── interactive_surface.py      # InteractiveSurface class
├── widgets/
│   ├── __init__.py
│   ├── plant_canvas.py             # PlantCanvas class
│   └── properties_panel.py         # PropertiesPanel class
├── windows/
│   ├── __init__.py
│   └── plant_editor.py             # Main window class
├── main.py                         # Application entry point
├── plant_watch.py                  # Original single-file version
└── README.md                       # This file
```

## Features

- **Interactive Canvas**: Drag and drop surfaces, select and modify properties
- **Surface Types**: Rectangle and triangle shapes
- **Customizable Properties**: Label, URL, dimensions, and colors
- **Background Images**: Upload and set background images for plant layouts
- **Modern UI**: Clean, organized interface with property panels

## Running the Application

### Option 1: Run the refactored version (recommended)
```bash
python main.py
```

### Option 2: Run the original single-file version
```bash
python plant_watch.py
```

## Dependencies

- PySide6
- Python 3.6+

## Usage

1. **Upload Background**: Click "Upload Background Image" to set a plant layout background
2. **Add Surfaces**: Use "Add Rectangle" or "Add Triangle" buttons to place surfaces
3. **Select Surfaces**: Click on surfaces to select them and modify properties
4. **Edit Properties**: Change label, URL, dimensions, and colors in the properties panel
5. **Move Surfaces**: Drag surfaces around the canvas to reposition them
6. **Open URLs**: Double-click surfaces to open their associated URLs in a web browser

## Architecture Benefits

The refactored structure provides:

- **Separation of Concerns**: Each class has its own file and responsibility
- **Maintainability**: Easier to locate and modify specific functionality
- **Reusability**: Components can be imported and used in other projects
- **Testing**: Individual components can be tested in isolation
- **Scalability**: Easy to add new features and components
