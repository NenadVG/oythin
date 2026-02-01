# NSlocker - Complete Project Documentation

## Project Overview

**Project Name:** NSlocker  
**Version:** 1.0  
**Platform:** Windows 10/11  
**Language:** Python 3.9+  
**GUI Framework:** PyQt6  
**License:** Custom  
**Created:** January 2024

### Purpose
NSlocker is a desktop security application designed to protect Windows computers from unauthorized USB device access by implementing real-time monitoring and an aggressive alarm/shutdown response system.

---

## Architecture

### System Design

```
┌─────────────────────────────────────────────────────┐
│                   NSlocker Application               │
├─────────────────────────────────────────────────────┤
│                                                      │
│  ┌──────────────┐        ┌───────────────┐         │
│  │  Main Window │◄──────►│ Config Manager│         │
│  │   (PyQt6)    │        │   (JSON I/O)  │         │
│  └──────┬───────┘        └───────────────┘         │
│         │                                           │
│         │                ┌───────────────┐         │
│         ├───────────────►│  USB Monitor  │         │
│         │                │  (WMI Thread) │         │
│         │                └───────┬───────┘         │
│         │                        │                  │
│  ┌──────▼───────┐       ┌───────▼───────┐         │
│  │ System Tray  │       │ Alarm System  │         │
│  │    Icon      │       │ (Matrix/Count)│         │
│  └──────────────┘       └───────────────┘         │
│                                                      │
└─────────────────────────────────────────────────────┘
         │                          │
         ▼                          ▼
   Windows System            Shutdown Command
     Tray API                  (subprocess)
```

### Component Breakdown

#### 1. ConfigManager
**Responsibility:** Data persistence and configuration management

**Key Methods:**
- `load_config()` - Load from JSON
- `save_config()` - Save to JSON
- `add_device()` - Add authorized device
- `remove_device()` - Remove device
- `toggle_device_status()` - Block/unblock
- `is_device_authorized()` - Check authorization
- `update_statistics()` - Refresh stats

**Data Structure:**
```python
{
    "authorized_devices": [
        {
            "id": str,           # Device ID from WMI
            "name": str,         # Friendly name
            "status": str,       # "Active" or "Blocked"
            "added_date": str    # ISO timestamp
        }
    ],
    "statistics": {
        "total_devices": int,
        "active_devices": int,
        "blocked_devices": int,
        "last_unauthorized_attempt": str or null,
        "unauthorized_attempts": int
    },
    "settings": {
        "auto_start": bool,
        "alarm_enabled": bool,
        "shutdown_enabled": bool
    }
}
```

#### 2. USBMonitor (QThread)
**Responsibility:** Background USB device monitoring

**Key Features:**
- Runs in separate thread to prevent UI blocking
- Uses WMI (Windows Management Instrumentation)
- Polls every 2 seconds
- Emits signals for device events

**Signals:**
- `unauthorized_device(device_id)` - Unauthorized device inserted
- `authorized_device(device_id)` - Authorized device inserted
- `device_removed(device_id)` - Any device removed

**Detection Logic:**
```python
1. Query WMI for all USB devices
2. Compare with previous scan (set difference)
3. Identify new devices (additions)
4. Identify removed devices (deletions)
5. For new devices:
   - Check authorization status
   - Emit appropriate signal
```

#### 3. MatrixWindow (QWidget)
**Responsibility:** Phase 1 of alarm - Matrix effect display

**Features:**
- Fullscreen, always-on-top
- Random falling characters
- Green color scheme
- 5-second duration
- Cannot be dismissed

**Implementation:**
- Custom `paintEvent()` for drawing
- QTimer for animation (50ms refresh)
- Duration timer for auto-close

#### 4. CountdownWindow (QWidget)
**Responsibility:** Phase 2 of alarm - Countdown display

**Features:**
- Fullscreen, always-on-top
- Large red countdown numbers
- Warning text
- Sound effects (winsound beeps)
- 3-second countdown

**Implementation:**
- QTimer for countdown (1-second intervals)
- Custom styling with inline CSS
- Signal emission on completion

#### 5. MainWindow (QMainWindow)
**Responsibility:** Primary user interface

**Panels:**
- **Left Panel:** Device list with controls
- **Right Panel:** Statistics display
- **Status Bar:** Real-time status
- **Menu Bar:** File, View, Help menus

**Key Features:**
- Dark theme application
- Device CRUD operations
- Real-time statistics
- System tray integration
- Alarm coordination

#### 6. AddDeviceDialog (QDialog)
**Responsibility:** Device addition interface

**Features:**
- List of connected USB devices (via WMI)
- Manual device ID entry
- Device naming
- Real-time device detection

#### 7. SystemTrayIcon (QSystemTrayIcon)
**Responsibility:** Background presence and quick access

**Features:**
- Custom icon ("NS" text)
- Context menu
- Notifications
- Double-click to show main window

---

## Technology Stack

### Core Technologies
- **Python 3.9+**: Main programming language
- **PyQt6**: GUI framework
- **WMI**: Windows device monitoring
- **JSON**: Configuration storage
- **Threading**: Background monitoring
- **subprocess**: System shutdown

### Python Packages
```
PyQt6==6.6.1        # GUI framework
WMI==1.5.1          # Windows Management
pywin32==306        # Windows API access
pyinstaller==6.3.0  # Executable builder
```

### Windows APIs Used
- **WMI (Win32_USBHub)**: USB device detection
- **Registry**: Startup configuration
- **Shutdown API**: System shutdown
- **System Tray**: Background running
- **winsound**: Alarm sounds

---

## File Structure

```
NSlocker/
│
├── nslocker.py              # Main application (3000+ lines)
├── requirements.txt         # Python dependencies
├── config.json             # Configuration data (runtime)
│
├── build.bat               # Windows build script
├── build.sh                # Linux build script
├── nslocker.spec           # PyInstaller spec file
│
├── register_startup.bat    # Startup registration
├── uninstall_startup.bat   # Startup removal
│
├── README.md               # Project overview
├── USER_GUIDE.md           # End-user documentation
├── TESTING_GUIDE.md        # Testing procedures
├── PROJECT_DOCS.md         # This file
│
└── dist/                   # Build output (after build)
    └── NSlocker.exe        # Compiled executable
```

---

## Data Flow Diagrams

### 1. Application Startup
```
Start NSlocker.exe
    │
    ├─> Check Admin Privileges
    │   └─> If not admin: Show error, exit
    │
    ├─> Load config.json
    │   ├─> If exists: Load data
    │   └─> If missing: Create default
    │
    ├─> Initialize USB Monitor Thread
    │   └─> Start background monitoring
    │
    ├─> Create Main Window
    │   └─> Hide immediately (start in tray)
    │
    └─> Show System Tray Icon
        └─> Ready for user interaction
```

### 2. Authorized Device Connection
```
User inserts USB device
    │
    └─> USB Monitor detects insertion
        │
        └─> Check device ID in authorized list
            │
            └─> Device found AND status="Active"
                │
                ├─> Emit authorized_device signal
                │
                └─> Main Window receives signal
                    │
                    └─> Show tray notification
                        └─> "Authorized device: [Name]"
```

### 3. Unauthorized Device Alarm Sequence
```
User inserts unknown USB device
    │
    └─> USB Monitor detects insertion
        │
        └─> Check device ID in authorized list
            │
            └─> Device NOT found OR status="Blocked"
                │
                ├─> Emit unauthorized_device signal
                │
                └─> Main Window receives signal
                    │
                    ├─> Set alarm_active flag
                    │
                    ├─> Log attempt in statistics
                    │
                    ├─> Show critical tray notification
                    │
                    └─> Start alarm sequence
                        │
                        ├─> Phase 1: Matrix Window (5s)
                        │   └─> Fullscreen green animation
                        │
                        └─> Phase 2: Countdown Window (3s)
                            ├─> Display: 3... 2... 1... 0
                            ├─> Play alarm sounds
                            │
                            └─> If countdown reaches 0:
                                └─> Execute shutdown command
```

### 4. Alarm Cancellation
```
During alarm sequence
    │
    └─> User removes USB device
        │
        └─> USB Monitor detects removal
            │
            └─> Check if removed device == current_unauthorized_device
                │
                └─> Match found
                    │
                    ├─> Clear alarm_active flag
                    │
                    ├─> Close Matrix Window (if open)
                    │
                    ├─> Close Countdown Window (if open)
                    │
                    └─> Show notification
                        └─> "Alarm Cancelled"
```

### 5. Device Management
```
User clicks "Add Device"
    │
    └─> Open AddDeviceDialog
        │
        ├─> Query WMI for connected devices
        │   └─> Display in list
        │
        └─> User selects device or enters ID manually
            │
            └─> User clicks "Add Device"
                │
                ├─> ConfigManager.add_device()
                │   ├─> Append to authorized_devices[]
                │   ├─> Update statistics
                │   └─> Save to config.json
                │
                └─> Refresh device list in UI
                    └─> Show success message
```

---

## Security Considerations

### Threat Model

**Protected Against:**
- Unauthorized USB devices (flash drives, hard drives)
- USB rubber ducky attacks (initial insertion)
- Physical data theft via USB
- Malicious USB device insertion

**NOT Protected Against:**
- BIOS-level USB access
- Users with admin rights modifying config
- Network-based attacks
- Attacks before NSlocker starts
- Physical theft of entire computer
- Sophisticated attackers with system access

### Security Features

1. **Device Whitelisting**: Only known devices allowed
2. **Real-time Monitoring**: Continuous 2-second polling
3. **Aggressive Response**: Automatic shutdown threat
4. **Alarm System**: Multiple warning phases
5. **Audit Trail**: Statistics tracking all attempts
6. **Offline Operation**: No network dependencies

### Limitations

1. **Config File**: Plain text, can be modified with admin access
2. **Admin Requirement**: Must run as admin (security vs. usability)
3. **Post-Boot**: Only protects after Windows and NSlocker start
4. **USB Device ID**: Can be spoofed with advanced hardware
5. **2-Second Delay**: Brief window before detection

### Best Practices

1. **Backup config.json**: Regular backups to prevent lockout
2. **Physical Security**: Combine with physical USB port locks
3. **User Education**: Train users on proper procedures
4. **Test Regularly**: Verify alarm system works
5. **Monitor Statistics**: Review unauthorized attempts
6. **Keep Updated**: Regular software updates

---

## Performance Characteristics

### Resource Usage
- **CPU**: < 1% average (spikes to 5% during USB polling)
- **RAM**: ~50-70 MB
- **Disk**: Minimal (only config.json writes)
- **Network**: None

### Response Times
- **USB Detection**: 0-2 seconds (polling interval)
- **Alarm Trigger**: < 100ms after detection
- **UI Update**: Immediate (<50ms)
- **Shutdown**: < 1 second after countdown

### Scalability
- **Authorized Devices**: Tested up to 100 devices
- **Long Running**: Stable for 24+ hours continuous operation
- **Memory**: No memory leaks detected in testing

---

## Error Handling

### Common Errors and Handling

1. **WMI Initialization Failure**
   - Cause: WMI service not running
   - Handling: Print error, retry after 5 seconds
   - User Impact: Monitoring delayed

2. **Config File Corruption**
   - Cause: Invalid JSON format
   - Handling: Create new default config
   - User Impact: Data loss (by design for safety)

3. **Admin Privileges Missing**
   - Cause: Not running as administrator
   - Handling: Show error dialog, exit
   - User Impact: Cannot run application

4. **USB Detection Errors**
   - Cause: WMI query failures
   - Handling: Catch exception, continue monitoring
   - User Impact: Potential missed detections (rare)

5. **Shutdown Command Failure**
   - Cause: Insufficient permissions or system error
   - Handling: Catch exception, log error
   - User Impact: Shutdown may not occur

---

## Build Process

### Building from Source

**Requirements:**
- Python 3.9+
- All dependencies from requirements.txt
- PyInstaller

**Steps:**
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Build executable (Windows)
build.bat

# 2. Build executable (Linux/macOS)
chmod +x build.sh
./build.sh

# 3. Executable created at:
dist/NSlocker.exe
```

### PyInstaller Configuration

**Key Options:**
- `--onefile`: Single executable
- `--windowed`: No console window
- `--name NSlocker`: Output name
- `--hidden-import WMI`: Include WMI module
- `uac_admin=True`: Request admin (in spec file)

### Build Output
- **Size**: ~30-50 MB (includes Python runtime)
- **Dependencies**: All bundled (standalone)
- **Platform**: Windows-specific

---

## Deployment

### Installation Steps

1. **Copy NSlocker.exe** to permanent location
2. **Run as Administrator** (first time)
3. **Configure authorized devices**
4. **Register for startup** (optional but recommended)
5. **Test alarm system** with unauthorized device

### Startup Registration

**Method 1: Registry (Automated)**
```batch
register_startup.bat
```

**Method 2: Manual**
1. Open Run (Win+R)
2. Type: `shell:startup`
3. Create shortcut to NSlocker.exe

**Registry Key:**
```
HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
Value: NSlocker
Data: "C:\Path\To\NSlocker.exe"
```

### Uninstallation

1. **Remove from startup:**
   ```batch
   uninstall_startup.bat
   ```
2. **Close NSlocker** (right-click tray → Exit)
3. **Delete NSlocker folder**
4. **Optional: Keep config.json for backup**

---

## Customization

### Theme Customization

Edit `apply_theme()` method in `nslocker.py`:

```python
def apply_theme(self):
    self.setStyleSheet("""
        QMainWindow {
            background-color: #1a1a1a;  /* Main background */
            color: #ffffff;              /* Text color */
        }
        QPushButton {
            background-color: #2d2d2d;  /* Button background */
            color: #ffffff;              /* Button text */
            border: 1px solid #404040;  /* Button border */
        }
        /* ... more styles ... */
    """)
```

### Alarm Timing Customization

**Matrix Duration:**
```python
# In MatrixWindow.__init__()
self.duration_timer.start(5000)  # Change 5000 to desired milliseconds
```

**Countdown Duration:**
```python
# In CountdownWindow.__init__()
self.count = 3  # Change starting number
self.timer.start(1000)  # Change interval (milliseconds)
```

### Monitoring Frequency

```python
# In USBMonitor.run()
time.sleep(2)  # Change polling interval (seconds)
```

### Settings Toggle

Edit `config.json`:
```json
{
    "settings": {
        "auto_start": true,      // Start with Windows
        "alarm_enabled": true,   // Enable alarm sequence
        "shutdown_enabled": false // Disable shutdown (for testing)
    }
}
```

---

## Future Enhancements

### Planned Features (v2.0)
1. **Password Protection**: Require password to modify settings
2. **Email Alerts**: Send email on unauthorized attempts
3. **Device Profiles**: Different rules for different device types
4. **Time-based Rules**: Allow devices only during specific hours
5. **Multi-user Support**: Different authorized lists per user
6. **Encrypted Config**: Encrypt config.json to prevent tampering
7. **Cloud Backup**: Sync authorized devices across computers
8. **Detailed Logging**: Comprehensive audit trail
9. **Custom Alarm**: User-selectable alarm sounds/visuals
10. **Mobile App**: Remote monitoring and management

### Technical Improvements
1. **Automated Testing**: Unit tests and integration tests
2. **Code Refactoring**: Separate into multiple modules
3. **Async USB Monitoring**: Use async/await instead of threading
4. **Database Storage**: SQLite instead of JSON
5. **Windows Service**: Run as actual Windows service
6. **Installer**: Professional installer (NSIS or similar)
7. **Auto-update**: Check for updates automatically
8. **Performance Optimization**: Reduce resource usage

---

## Known Issues

### Current Limitations

1. **USB Hub Detection**: May not detect devices behind some USB hubs
2. **Virtual Devices**: Some virtual USB devices not detected
3. **Rapid Insertion**: Very rapid insertion/removal (<1s) might be missed
4. **Large Device Lists**: UI slowdown with 100+ devices
5. **Windows Updates**: May prevent shutdown during updates

### Workarounds

1. **USB Hub Issues**: Add hub itself as authorized device
2. **Virtual Devices**: Manually add device IDs
3. **Rapid Insertion**: Reduce polling interval
4. **Large Lists**: Archive old devices
5. **Update Prevention**: Schedule updates appropriately

---

## Contributing

### Code Style

- **PEP 8**: Follow Python style guide
- **Comments**: Document complex logic
- **Type Hints**: Use where appropriate
- **Docstrings**: All public methods

### Testing Requirements

- All new features must include tests
- Follow TESTING_GUIDE.md procedures
- Manual testing on Windows 10 and 11
- Performance benchmarking for major changes

### Pull Request Process

1. Fork repository
2. Create feature branch
3. Implement changes
4. Add tests
5. Update documentation
6. Submit pull request

---

## Support and Contact

### Documentation
- README.md - Overview and quick start
- USER_GUIDE.md - Detailed user instructions
- TESTING_GUIDE.md - Testing procedures
- PROJECT_DOCS.md - Technical documentation

### Troubleshooting
1. Check USER_GUIDE.md troubleshooting section
2. Review TESTING_GUIDE.md for known issues
3. Check config.json for configuration errors
4. Verify admin privileges
5. Test with simple authorized device

---

## License and Legal

### Terms of Use
- Software provided "as is"
- No warranty expressed or implied
- Use at your own risk
- Author not liable for data loss or system damage

### Redistribution
- Include all documentation
- Maintain attribution
- Do not claim as own work

---

## Changelog

### Version 1.0 (January 2024)
- Initial release
- Real-time USB monitoring via WMI
- Device authorization system (add, block, delete)
- Matrix effect alarm (5 seconds)
- Countdown alarm with sound (3 seconds)
- Automatic shutdown on unauthorized device
- System tray integration
- Dark security theme UI
- Statistics dashboard
- Configuration persistence (JSON)
- Windows startup registration
- Complete documentation

---

## Acknowledgments

### Technologies
- PyQt6 - GUI framework
- WMI - Windows device monitoring
- PyInstaller - Executable creation
- Python - Programming language

### Inspiration
- Enterprise USB security systems
- Physical security protocols
- The Matrix (visual effects)
- Windows security best practices

---

*NSlocker Project Documentation v1.0 - Complete Technical Reference*
*Last Updated: January 2024*
