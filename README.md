# Manufacturing Plant Layout Editor

A Python-based desktop application for creating and managing manufacturing plant layouts with interactive surfaces and email notifications.

## Features

### 🏭 **Plant Layout Management**
- Interactive canvas for designing plant layouts
- Add and position rectangular surfaces representing equipment/areas
- Upload background images (factory floor plans)
- Real-time property editing (size, labels, URLs)
- Drag and drop functionality

### 💾 **Data Persistence**
- Auto-save functionality with customizable intervals
- Manual save/load entire workspace
- JSON-based storage format
- Session restoration on startup

### 📧 **Email Notifications**
- Scrape notifications from email accounts (Gmail, Outlook, etc.)
- Smart notification detection and filtering
- Priority classification (High/Normal/Low)
- Auto-refresh with configurable intervals
- Secure IMAP connection support

### 🎨 **User Interface**
- Modern PySide6-based GUI
- Properties panel for editing selected surfaces
- Visual feedback (hover effects, selection highlighting)
- Status bar with operation feedback

## Installation

### Prerequisites
- Python 3.8 or higher ([Download here](https://python.org/downloads/))
- Git (for cloning the repository)

### Quick Start
1. **Clone the repository:**
```bash
git clone https://github.com/Mohamed-aziz-zorgui/Manufacturing_plantation.git
cd Manufacturing_plantation
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the application:**
```bash
python main.py
```

### Alternative Installation
If you prefer to install dependencies manually:
```bash
pip install PySide6>=6.5.0
python main.py
```

### First Run
- The application will create necessary data files automatically
- No additional configuration required for basic functionality
- For email notifications, see the Configuration section below

## Usage

### Basic Operations
1. **Add Surfaces**: Click "Add Rectangle" to create new equipment areas
2. **Edit Properties**: Select a surface to edit its label, URL, and dimensions
3. **Background Images**: Upload floor plans using "Upload Background Image"
4. **Save Work**: Use "Save All" or enable "Auto-Save" for automatic persistence

### Email Notifications
1. Click "Notifications" in the toolbar
2. Configure your email settings:
   - Email address
   - App password (for Gmail) or regular password
   - IMAP server settings
3. Click "Refresh Notifications" to fetch emails
4. Enable auto-refresh for periodic updates

### Keyboard Shortcuts
- **Drag**: Move surfaces around the canvas
- **Click**: Select surfaces to edit properties
- **Double-click**: Open associated URLs in browser

## Configuration

### Email Setup (Gmail)
1. Enable 2-factor authentication on your Google account
2. Generate an App Password:
   - Go to Google Account → Security → 2-step verification → App passwords
   - Generate password for "Mail"
   - Use this app password in the application

## Project Structure

```
Manufacturing_plantation/
├── main.py                 # Application entry point
├── models/
│   ├── __init__.py
│   └── interactive_surface.py  # Surface model
├── widgets/
│   ├── __init__.py
│   ├── plant_canvas.py     # Main canvas widget
│   └── properties_panel.py # Properties editor
├── windows/
│   ├── __init__.py
│   ├── plant_editor.py     # Main window
│   └── notifications_window.py # Email notifications
├── utils/
│   ├── __init__.py
│   └── email_scraper.py    # Email scraping utility
├── .gitignore
└── README.md
```

## Data Files
- `plant_layout.json` - Workspace data (surfaces, background)
- `notifications_config.json` - Email configuration
- `notifications_data.json` - Cached notifications

## Development

### Architecture
The application follows a modular architecture:

- **Models**: Data structures (InteractiveSurface)
- **Widgets**: Reusable UI components (Canvas, Properties Panel)
- **Windows**: Main application windows
- **Utils**: Helper modules (Email scraping)

### Key Components
- **PlantEditor**: Main window coordinator
- **PlantCanvas**: Drawing area with surface management
- **PropertiesPanel**: Surface property editor
- **InteractiveSurface**: Individual surface objects
- **EmailScraper**: Email notification handler

## Troubleshooting

### Installation Issues

**Python Command Not Found**
- Ensure Python is installed and added to PATH
- Try `python3` instead of `python`
- On Windows, try `py` command

**PySide6 Installation Failed**
- Update pip: `pip install --upgrade pip`
- Try with user flag: `pip install --user PySide6`
- On Linux: Install system dependencies first
  ```bash
  sudo apt-get install python3-dev python3-pip
  ```

**Application Won't Start**
- Verify Python version: `python --version` (should be 3.8+)
- Check if all dependencies installed: `pip list | grep PySide6`
- Run from project directory containing `main.py`

### Runtime Issues

**Email Connection Failed**
- Verify IMAP settings and credentials
- For Gmail, ensure you're using an App Password
- Check firewall/network restrictions

**Surfaces Not Saving**
- Ensure write permissions in application directory
- Check if auto-save is enabled
- Manually save using "Save All" button

**Background Image Not Loading**
- Verify image file format (PNG, JPG, JPEG, BMP, GIF)
- Check file path accessibility

## License

MIT License - feel free to use and modify for your projects.

## Contact

Mohamed Aziz Zorgui - [GitHub](https://github.com/Mohamed-aziz-zorgui)
