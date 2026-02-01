# NSlocker - USB Security Guard Application

## Overview

NSlocker is a Windows desktop security application that monitors all USB connections in real-time and only allows access to pre-authorized USB devices. Any unauthorized USB device triggers a security alarm sequence that can lead to system shutdown if not removed.

## Features

### Core Security Features
- **Real-time USB Monitoring**: Continuous monitoring of all USB device connections
- **Device Authorization**: Only pre-authorized USB devices can access the system
- **Alarm System**: Multi-phase alarm sequence for unauthorized devices
  - Phase 1: Matrix effect display (5 seconds)
  - Phase 2: Countdown with warning (3 seconds)
  - Phase 3: System shutdown if device not removed
- **Automatic Startup**: Runs automatically when Windows starts
- **System Tray Operation**: Runs silently in the background

### Device Management
- Add new authorized USB devices
- List all authorized devices with status
- Toggle devices between Active/Blocked status
- Delete devices from authorized list
- Manual device ID entry or selection from connected devices

### User Interface
- Dark "security agency" themed interface
- Statistics dashboard
- Real-time status updates
- System tray integration
- Easy device management

## System Requirements

- **Operating System**: Windows 10 or Windows 11
- **Privileges**: Administrator rights required
- **Python**: 3.9 or higher (for running from source)
- **Network**: No internet connection required (fully offline)

## Installation

### Option 1: Using Pre-built Executable (Recommended)

1. Download `NSlocker.exe` from the release
2. Right-click `NSlocker.exe` and select "Run as Administrator"
3. The application will start minimized to the system tray

### Option 2: Building from Source

1. **Install Python 3.9+** from python.org

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   python nslocker.py
   ```

4. **Build Executable** (Optional):
   ```bash
   build.bat
   ```
   The executable will be created in the `dist` folder.

## Configuration

### First-Time Setup

1. **Launch NSlocker** (run as Administrator)
2. **Access the main window** by double-clicking the system tray icon
3. **Add your USB devices**:
   - Click "Add Device"
   - Either select from currently connected devices or enter device ID manually
   - Give the device a friendly name
   - Click "Add Device"

### Registering for Startup

To have NSlocker start automatically with Windows:

1. Navigate to the NSlocker folder
2. Right-click `register_startup.bat`
3. Select "Run as Administrator"

This adds NSlocker to the Windows startup registry.

## Usage

### Main Interface

**Opening the Main Window**:
- Double-click the NSlocker icon in the system tray
- Or right-click → "Show NSlocker"

**Main Window Sections**:
- **Left Panel**: List of authorized USB devices
- **Right Panel**: Security statistics
- **Status Bar**: Real-time monitoring status

### Managing Devices

**Adding a Device**:
1. Click "Add Device"
2. Select from connected devices or enter ID manually
3. Enter a friendly name
4. Click "Add Device"

**Blocking/Unblocking a Device**:
1. Select the device from the list
2. Click "Block/Unblock"
3. Status changes between Active (🟢) and Blocked (🔴)

**Deleting a Device**:
1. Select the device from the list
2. Click "Delete"
3. Confirm deletion

**Refreshing the List**:
- Click "Refresh" to update the device list

### System Tray

**Icon**: Black square with white "NS" text

**Right-Click Menu**:
- Show NSlocker - Opens main window
- Settings - Opens main window
- Exit - Closes NSlocker (requires confirmation)

### Alarm Sequence

When an **unauthorized USB device** is detected:

1. **Phase 1 - Matrix Effect** (5 seconds)
   - Fullscreen window with green falling characters
   - Cannot be closed or minimized

2. **Phase 2 - Countdown** (3 seconds)
   - Large red countdown: 3... 2... 1... 0
   - Warning sound plays
   - Message: "REMOVE USB DEVICE NOW!"

3. **Phase 3 - Shutdown**
   - If USB device is still connected when countdown reaches 0
   - System shutdown command is executed: `shutdown /s /t 0`

**Stopping the Alarm**:
- Physically remove the unauthorized USB device
- Alarm cancels immediately upon device removal

### Configuration File

NSlocker stores all data in `config.json` in the application directory:

```json
{
    "authorized_devices": [
        {
            "id": "USB\\VID_1234&PID_5678\\Serial123",
            "name": "My USB Drive",
            "status": "Active",
            "added_date": "2024-01-30 10:30:00"
        }
    ],
    "statistics": {
        "total_devices": 1,
        "active_devices": 1,
        "blocked_devices": 0,
        "last_unauthorized_attempt": null,
        "unauthorized_attempts": 0
    },
    "settings": {
        "auto_start": true,
        "alarm_enabled": true,
        "shutdown_enabled": true
    }
}
```

## Technical Details

### Architecture

**Components**:
- `ConfigManager`: Handles JSON configuration storage
- `USBMonitor`: Background thread for USB monitoring via WMI
- `MatrixWindow`: Fullscreen Matrix effect display
- `CountdownWindow`: Fullscreen countdown display
- `MainWindow`: Main application interface
- `AddDeviceDialog`: Device addition dialog

**Technologies**:
- **PyQt6**: GUI framework
- **WMI**: Windows Management Instrumentation for USB detection
- **Threading**: Background USB monitoring
- **JSON**: Configuration storage

### USB Detection

NSlocker uses Windows WMI (Windows Management Instrumentation) to detect USB devices:

```python
wmi.WMI().Win32_USBHub()
```

Each USB device has a unique `DeviceID` which is used for authorization.

### Security Features

- Runs with administrator privileges
- Monitors USB connections every 2 seconds
- Fullscreen alarm windows prevent easy dismissal
- System shutdown as ultimate protection
- Offline operation (no network required)

## FAQ

**Q: Can I disable the shutdown feature?**
A: Yes, edit `config.json` and set `"shutdown_enabled": false`

**Q: What happens if I lose my config.json file?**
A: NSlocker creates a new default config, but you'll need to re-add all authorized devices.

**Q: Can I use this on multiple computers?**
A: Yes, but each computer needs its own installation and configuration.

**Q: Does NSlocker work with external hard drives?**
A: Yes, any USB-connected device can be authorized.

**Q: Can I run NSlocker without admin rights?**
A: No, administrator privileges are required for USB monitoring and system shutdown.

**Q: How do I find my USB device ID?**
A: Use the "Get from Connected Devices" button in the Add Device dialog.

**Q: Can I whitelist all devices temporarily?**
A: No, this would defeat the security purpose. You can block/unblock individual devices.

## Troubleshooting

**NSlocker won't start**:
- Ensure you're running as Administrator
- Check if Python and dependencies are installed
- Verify Windows 10/11 compatibility

**USB devices not detected**:
- Check administrator privileges
- Ensure WMI service is running
- Try refreshing the device list

**Alarm doesn't trigger**:
- Verify `"alarm_enabled": true` in config.json
- Check if device is already authorized
- Restart NSlocker

**Can't add devices**:
- Check write permissions for config.json
- Ensure valid device ID
- Try running as Administrator

## Security Considerations

⚠️ **Important Security Notes**:

1. **Administrator Access**: Anyone with admin rights can modify config.json
2. **Physical Security**: NSlocker cannot prevent USB access at BIOS level
3. **Backup**: Keep a backup of config.json to prevent lockout
4. **Testing**: Test alarm sequence before deploying in production
5. **Shutdown Risk**: Ensure shutdown feature is appropriate for your use case

## Development

### Project Structure
```
NSlocker/
├── nslocker.py          # Main application code
├── requirements.txt     # Python dependencies
├── build.bat           # Build script
├── register_startup.bat # Startup registration
├── config.json         # Configuration file (created at runtime)
├── README.md           # This file
└── dist/               # Built executable (after build)
    └── NSlocker.exe
```

### Building

To build the executable:
```bash
build.bat
```

This creates a single `NSlocker.exe` file in the `dist/` folder using PyInstaller.

### Modifying

Key files to modify:
- `nslocker.py`: Main application logic
- `config.json`: Default settings
- Theme colors: Search for hex color codes in `apply_theme()`
- Alarm timing: Modify timer values in alarm classes

## License

This software is provided "as is" without warranty. Use at your own risk.

## Support

For issues or questions:
1. Check the FAQ section
2. Review the Troubleshooting guide
3. Check the configuration file for errors

## Version History

**v1.0** - Initial Release
- Real-time USB monitoring
- Device authorization system
- Matrix effect alarm
- Countdown shutdown sequence
- System tray integration
- Dark security theme

---

**NSlocker** - Protecting your system, one USB at a time. 🛡️
