# Save Features for Plant Layout Editor

## Overview
The Plant Layout Editor now includes comprehensive save functionality to prevent data loss and enable persistent storage of your work.

## Features

### 1. Individual Shape Saving
- Each shape (rectangle, triangle) has a "Save Surface" button in the properties panel
- Click the button to save the current shape's properties to a local JSON file
- Files are saved as `surface_[unique_id].json` in the app directory

### 2. Global Save/Load
- **Save All Button**: Saves the entire canvas state including all shapes, positions, and background
- **Load All Button**: Restores the previous session with all shapes and background
- Data is saved to `plant_layout.json` in the app directory

### 3. Auto-Save
- **Auto-Save Toggle**: Turn on/off automatic saving
- When enabled, saves every 30 seconds automatically
- Also triggers when you modify shape properties or move shapes
- Status bar shows save confirmation messages

### 4. Persistent Storage
- All data is saved locally in JSON format
- No internet connection required
- Data persists between app sessions
- Automatically loads your previous work when you restart the app

## How to Use

### Saving Individual Shapes
1. Select a shape on the canvas
2. Modify its properties in the right panel
3. Click "Save Surface" to save that specific shape

### Saving Everything
1. Click "Save All" in the top toolbar
2. You'll see a confirmation message
3. All shapes, positions, and background are saved

### Loading Previous Work
1. Click "Load All" to restore your previous session
2. The app automatically loads your work on startup

### Auto-Save
1. Click "Auto-Save: OFF" to turn it on
2. The button will show "Auto-Save: ON"
3. Your work will be automatically saved every 30 seconds
4. Click again to turn it off

## File Locations
- **Individual shapes**: `surface_[id].json` files
- **Complete layout**: `plant_layout.json`
- **Background images**: Referenced by file path (make sure images remain accessible)

## Tips
- Use "Save All" before closing the app to ensure your work is preserved
- Enable auto-save for worry-free editing
- Individual shape saves are useful for backing up specific components
- The app remembers your background image, but keep the image file accessible

## Troubleshooting
- If loading fails, check that the JSON files are in the same directory as the app
- Background images must remain in their original locations
- If you get save errors, check that the app has write permissions in its directory
