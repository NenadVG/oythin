# NSlocker User Guide

## Table of Contents
1. [Introduction](#introduction)
2. [Installation](#installation)
3. [First-Time Setup](#first-time-setup)
4. [Daily Usage](#daily-usage)
5. [Understanding the Alarm](#understanding-the-alarm)
6. [Best Practices](#best-practices)
7. [Advanced Features](#advanced-features)

---

## Introduction

Welcome to NSlocker, your USB Security Guard! NSlocker is designed to protect your Windows computer from unauthorized USB devices by monitoring all USB connections in real-time.

### What NSlocker Does
- Monitors all USB ports continuously
- Allows only pre-authorized USB devices
- Triggers security alarm for unauthorized devices
- Can shutdown your computer to prevent data theft

### What NSlocker Doesn't Do
- It doesn't scan for viruses (use antivirus software)
- It doesn't encrypt your data (use BitLocker)
- It doesn't protect against network attacks (use firewall)

---

## Installation

### Step 1: Download NSlocker
Download the `NSlocker.exe` file to a permanent location on your computer. Recommended locations:
- `C:\Program Files\NSlocker\`
- `C:\Users\YourName\Applications\NSlocker\`

**Important**: Don't run NSlocker from temporary locations like Downloads or Desktop.

### Step 2: Run as Administrator
1. Right-click `NSlocker.exe`
2. Select "Run as Administrator"
3. If User Account Control (UAC) appears, click "Yes"

### Step 3: Verify Installation
Look for the NSlocker icon in your system tray (bottom-right corner of screen, near the clock). It appears as a black square with white "NS" letters.

---

## First-Time Setup

### Adding Your First USB Device

1. **Prepare Your USB Device**
   - Insert your USB device into the computer
   - Wait for Windows to recognize it

2. **Open NSlocker**
   - Double-click the NSlocker icon in the system tray
   - The main window will appear

3. **Add the Device**
   - Click the "Add Device" button
   - The "Add Authorized USB Device" dialog will appear
   - You'll see a list of currently connected USB devices

4. **Select Your Device**
   - Find your USB device in the list
   - Click on it to select it
   - The Device ID will auto-fill in the "Device ID" field

5. **Name Your Device**
   - Enter a friendly name (e.g., "My Work USB", "Backup Drive")
   - This name helps you identify the device later

6. **Confirm**
   - Click "Add Device"
   - You'll see a success message
   - The device now appears in your authorized list with a green circle (🟢)

### Adding Multiple Devices

Repeat the process above for each USB device you want to authorize:
- USB flash drives
- External hard drives
- USB keyboards/mice
- USB printers
- Card readers
- Any USB device you regularly use

**Tip**: Add all your devices during initial setup to avoid triggering the alarm later.

---

## Daily Usage

### Normal Operation

When NSlocker is running:
- The system tray icon is visible
- USB monitoring is active
- You can use authorized devices normally

### Connecting Authorized USB Devices

1. Insert your USB device
2. You'll see a brief notification: "USB Device Connected - Authorized device: [Name]"
3. Use the device normally
4. No alarm will trigger

### What If You Forget to Authorize a Device?

If you insert an unauthorized device:
1. **Alarm will trigger immediately**
2. **Don't panic!** Simply remove the USB device
3. The alarm will cancel automatically
4. Later, you can authorize the device properly

---

## Understanding the Alarm

### When Does the Alarm Trigger?

The alarm activates when:
- An **unauthorized** USB device is inserted
- The device is **not** in your authorized list
- The device status is **not** "Blocked"

### Alarm Sequence

**Phase 1: Matrix Effect (5 seconds)**
- Fullscreen window appears
- Green falling characters (like the movie "The Matrix")
- Cannot be closed or minimized
- Purpose: Alert you and give time to react

**Phase 2: Countdown (3 seconds)**
- Large red numbers countdown: 3... 2... 1... 0
- Warning sound plays repeatedly
- Message displays: "REMOVE USB DEVICE NOW!"
- Purpose: Final warning before shutdown

**Phase 3: Shutdown**
- If USB device is still connected at 0
- Computer will shutdown immediately
- All unsaved work will be lost
- Purpose: Prevent potential data theft

### How to Stop the Alarm

**Simple Solution**: Remove the USB device physically
- Unplug the USB device immediately
- Alarm cancels instantly
- Computer will not shutdown
- You can continue working normally

### False Alarm?

If the alarm triggered for your own device:
1. Remove the device during the alarm
2. Open NSlocker main window
3. Click "Add Device"
4. Authorize your device
5. Now you can use it without triggering alarms

---

## Best Practices

### Security Best Practices

1. **Authorize Only Your Devices**
   - Don't authorize unknown USB devices
   - Verify device ownership before authorizing

2. **Regular Reviews**
   - Monthly: Review your authorized device list
   - Remove devices you no longer use
   - Check for unfamiliar entries

3. **Physical Security**
   - Keep your authorized USB devices secure
   - Don't lend them to others
   - Label them clearly

4. **Backup Configuration**
   - Copy `config.json` to a safe location
   - Keep it updated when you add/remove devices
   - Store backup on a non-USB location

### Usage Best Practices

1. **Stay Alert**
   - Don't disable NSlocker unless necessary
   - Take alarm triggers seriously
   - Investigate any unexpected alarms

2. **Educate Others**
   - Inform family/colleagues about NSlocker
   - Explain not to insert unknown USB devices
   - Show them how to check the authorized list

3. **Test Regularly**
   - Use a test USB device (not authorized)
   - Verify alarm triggers correctly
   - Practice removing device quickly

4. **Keep NSlocker Running**
   - Don't close NSlocker unnecessarily
   - It uses minimal resources
   - Protection only works when running

---

## Advanced Features

### Blocking Devices Temporarily

Sometimes you want to keep a device authorized but temporarily prevent its use:

1. Open NSlocker main window
2. Select the device from the list
3. Click "Block/Unblock"
4. Device status changes to "Blocked" (🔴)
5. Device will trigger alarm if inserted
6. Click "Block/Unblock" again to re-enable

**Use Cases**:
- Temporarily block a USB drive you lent to someone
- Block devices during sensitive work
- Testing alarm system

### Manual Device ID Entry

If you can't connect the device right now but know its ID:

1. Click "Add Device"
2. Enter the Device ID manually in the "Device ID" field
3. Format: `USB\VID_XXXX&PID_XXXX\SerialNumber`
4. Enter a friendly name
5. Click "Add Device"

**Finding Device ID**:
- Device Manager → USB Controllers
- Right-click device → Properties → Details
- Select "Device instance path" or "Hardware IDs"

### Viewing Statistics

The statistics panel shows:
- **Total Devices**: Number of authorized devices
- **Active Devices**: Currently enabled devices
- **Blocked Devices**: Temporarily blocked devices
- **Unauthorized Attempts**: How many times alarm triggered
- **Last Attempt**: When the last alarm occurred

**Use Statistics For**:
- Security auditing
- Monitoring unusual activity
- Reporting security incidents

### System Tray Quick Actions

Right-click the NSlocker icon:
- **Show NSlocker**: Open main window
- **Settings**: Open main window (same as Show)
- **Exit**: Close NSlocker (asks for confirmation)

### Configuration File

Advanced users can edit `config.json` directly:

**Location**: Same folder as NSlocker.exe

**Important Settings**:
```json
{
    "settings": {
        "auto_start": true,        // Start with Windows
        "alarm_enabled": true,      // Enable alarm sequence
        "shutdown_enabled": true    // Enable shutdown
    }
}
```

**Disable Shutdown** (for testing):
Set `"shutdown_enabled": false` to disable computer shutdown while keeping alarm active.

### Automatic Startup

To make NSlocker start automatically with Windows:

**Method 1: Registry (Recommended)**
1. Run `register_startup.bat` as Administrator
2. Verify success message
3. Restart computer to test

**Method 2: Manual**
1. Press `Win + R`
2. Type `shell:startup` and press Enter
3. Create shortcut to NSlocker.exe in the folder
4. Restart computer to test

**Verify Startup**:
After restart, check system tray for NSlocker icon.

---

## Troubleshooting Common Issues

### NSlocker Won't Start
- **Solution**: Run as Administrator
- **Check**: Windows 10/11 compatibility
- **Verify**: All files in same folder

### Alarm Triggers for Authorized Device
- **Cause**: Device not in authorized list or blocked
- **Solution**: Check device status in main window
- **Fix**: Re-add device or unblock it

### Can't Add Devices
- **Check**: Running as Administrator
- **Verify**: config.json is not read-only
- **Try**: Restart NSlocker

### System Tray Icon Missing
- **Check**: NSlocker is running (Task Manager)
- **Try**: Click up arrow (^) in system tray
- **Restart**: Close and restart NSlocker

### Alarm Doesn't Trigger
- **Verify**: alarm_enabled is true in config.json
- **Check**: Device is truly unauthorized
- **Test**: Use a known unauthorized device

---

## Quick Reference Card

### Essential Actions
| Action | Steps |
|--------|-------|
| **Open NSlocker** | Double-click system tray icon |
| **Add Device** | Click Add Device → Select device → Enter name → Add |
| **Block Device** | Select device → Block/Unblock |
| **Stop Alarm** | Remove USB device physically |
| **Exit NSlocker** | Right-click icon → Exit → Confirm |

### Emergency Procedures
| Situation | Action |
|-----------|--------|
| **Alarm triggered accidentally** | Remove USB device immediately |
| **Need to add urgent device** | Remove device → Open NSlocker → Add device → Reconnect |
| **NSlocker not responding** | Task Manager → End NSlocker → Restart as Admin |
| **Lost config file** | Recreate authorized list from scratch |

---

## Getting Help

If you encounter issues:
1. Read this guide thoroughly
2. Check the README.md file
3. Review config.json for errors
4. Test with a simple authorized device
5. Restart NSlocker as Administrator

---

## Conclusion

NSlocker is a powerful security tool that helps protect your computer from unauthorized USB access. By following this guide, you can:
- Set up NSlocker correctly
- Use it effectively every day
- Respond appropriately to alarms
- Maintain good security practices

Remember: **Security is a process, not a product.** NSlocker is one tool in your security toolkit. Combine it with:
- Strong passwords
- Updated antivirus
- Regular backups
- Physical security
- User awareness

Stay safe! 🛡️

---

*NSlocker User Guide v1.0 - Last Updated: January 2024*
