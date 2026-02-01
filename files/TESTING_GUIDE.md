# NSlocker Testing Guide

## Overview
This guide provides comprehensive testing procedures for NSlocker to ensure all features work correctly.

---

## Pre-Testing Setup

### Requirements
- Windows 10 or 11 computer
- Administrator privileges
- At least 2 USB devices (for testing)
- Python 3.9+ (if testing from source)

### Safety Precautions
⚠️ **IMPORTANT**: Before testing shutdown features:
1. Save all work in other applications
2. Close all important programs
3. Test on a non-production machine if possible
4. Keep backup of important data

### Initial Configuration
1. Set `"shutdown_enabled": false` in config.json during initial testing
2. This prevents accidental shutdowns
3. Enable it only for final shutdown testing

---

## Test Suite

### 1. Installation Tests

#### Test 1.1: Administrator Privileges Check
**Steps:**
1. Run NSlocker without admin rights
2. Expected: Error message about admin requirements

**Steps:**
1. Run NSlocker as Administrator
2. Expected: Application starts successfully

**Result:** ☐ Pass ☐ Fail

#### Test 1.2: First Launch
**Steps:**
1. Launch NSlocker for the first time
2. Check system tray for icon

**Expected:**
- NSlocker icon appears in system tray
- config.json is created in application directory
- No error messages

**Result:** ☐ Pass ☐ Fail

#### Test 1.3: Configuration File Creation
**Steps:**
1. Delete config.json
2. Launch NSlocker
3. Check if config.json is recreated

**Expected:**
- config.json created with default values
- All fields present and valid

**Result:** ☐ Pass ☐ Fail

---

### 2. User Interface Tests

#### Test 2.1: Main Window Opening
**Steps:**
1. Double-click system tray icon

**Expected:**
- Main window appears
- Dark theme applied correctly
- All panels visible (device list, statistics)
- Menu bar present

**Result:** ☐ Pass ☐ Fail

#### Test 2.2: System Tray Menu
**Steps:**
1. Right-click system tray icon

**Expected:**
- Menu appears with options:
  - Show NSlocker
  - Settings
  - Exit

**Result:** ☐ Pass ☐ Fail

#### Test 2.3: Window Minimize to Tray
**Steps:**
1. Open main window
2. Click X (close) button

**Expected:**
- Window closes
- Application continues running
- Icon remains in tray

**Result:** ☐ Pass ☐ Fail

#### Test 2.4: Theme and Styling
**Steps:**
1. Open main window
2. Inspect all UI elements

**Expected:**
- Dark background (#1a1a1a)
- White text readable
- Buttons have correct hover effects
- Status bar shows green text

**Result:** ☐ Pass ☐ Fail

---

### 3. Device Management Tests

#### Test 3.1: Add Device via Selection
**Steps:**
1. Insert a USB device
2. Click "Add Device"
3. Select device from connected devices list
4. Enter a name
5. Click "Add Device"

**Expected:**
- Device appears in authorized list
- Green circle (🟢) shows Active status
- config.json updated
- Statistics updated

**Result:** ☐ Pass ☐ Fail

#### Test 3.2: Add Device Manual Entry
**Steps:**
1. Click "Add Device"
2. Manually enter a device ID
3. Enter a name
4. Click "Add Device"

**Expected:**
- Device added successfully
- Appears in list with entered information

**Result:** ☐ Pass ☐ Fail

#### Test 3.3: Block/Unblock Device
**Steps:**
1. Select an authorized device
2. Click "Block/Unblock"
3. Check status change
4. Click "Block/Unblock" again

**Expected:**
- Status toggles between Active (🟢) and Blocked (🔴)
- config.json updated
- Statistics updated

**Result:** ☐ Pass ☐ Fail

#### Test 3.4: Delete Device
**Steps:**
1. Select a device
2. Click "Delete"
3. Confirm deletion

**Expected:**
- Confirmation dialog appears
- Device removed from list
- config.json updated
- Statistics updated

**Result:** ☐ Pass ☐ Fail

#### Test 3.5: Refresh Device List
**Steps:**
1. Click "Refresh"

**Expected:**
- Device list updates
- No errors

**Result:** ☐ Pass ☐ Fail

#### Test 3.6: Get Connected Devices
**Steps:**
1. Insert multiple USB devices
2. Click "Add Device"
3. Check connected devices list

**Expected:**
- All USB devices appear in list
- Device IDs shown correctly
- Can select any device

**Result:** ☐ Pass ☐ Fail

---

### 4. USB Monitoring Tests

#### Test 4.1: Authorized Device Connection
**Steps:**
1. Remove an authorized USB device
2. Wait 5 seconds
3. Insert the authorized device

**Expected:**
- No alarm triggers
- Tray notification: "USB Device Connected - Authorized device: [name]"
- Device works normally

**Result:** ☐ Pass ☐ Fail

#### Test 4.2: Unauthorized Device Detection
**Steps:**
1. Insert a USB device NOT in authorized list
2. Observe alarm sequence

**Expected:**
- Alarm triggers immediately
- Matrix window appears

**Result:** ☐ Pass ☐ Fail

#### Test 4.3: Blocked Device Handling
**Steps:**
1. Set an authorized device to "Blocked"
2. Insert that device

**Expected:**
- Alarm triggers (treats as unauthorized)
- Matrix window appears

**Result:** ☐ Pass ☐ Fail

#### Test 4.4: Multiple Device Insertion
**Steps:**
1. Insert 3 authorized devices quickly

**Expected:**
- All devices recognized
- No alarm triggers
- 3 separate notifications

**Result:** ☐ Pass ☐ Fail

#### Test 4.5: Device Removal Detection
**Steps:**
1. Insert authorized device
2. Remove it
3. Check monitoring continues

**Expected:**
- Removal detected
- Monitoring continues normally
- No errors

**Result:** ☐ Pass ☐ Fail

---

### 5. Alarm System Tests

#### Test 5.1: Matrix Effect Display
**Steps:**
1. Insert unauthorized USB device
2. Observe Phase 1

**Expected:**
- Fullscreen window appears immediately
- Green falling characters (Matrix effect)
- Black background
- Cannot close or minimize
- Duration: 5 seconds

**Result:** ☐ Pass ☐ Fail

#### Test 5.2: Countdown Display
**Steps:**
1. Continue from Test 5.1
2. Observe Phase 2 after Matrix ends

**Expected:**
- Fullscreen countdown window
- Large red numbers: 3, 2, 1, 0
- Font: Consolas, bold, huge (300px)
- Warning text visible
- Warning sound plays
- Duration: 3 seconds (countdown)

**Result:** ☐ Pass ☐ Fail

#### Test 5.3: Alarm Cancellation (Device Removal)
**Steps:**
1. Insert unauthorized device
2. During Matrix or countdown, remove USB device

**Expected:**
- Alarm stops immediately
- All alarm windows close
- Notification: "Alarm Cancelled - USB device was removed"
- No shutdown

**Result:** ☐ Pass ☐ Fail

#### Test 5.4: Warning Sound
**Steps:**
1. Insert unauthorized device
2. Listen for sound during countdown

**Expected:**
- Beeping/alarm sound plays
- Repeats during countdown
- Loud enough to hear

**Result:** ☐ Pass ☐ Fail

#### Test 5.5: Fullscreen Behavior
**Steps:**
1. During alarm, try to:
   - Press Alt+F4
   - Click elsewhere
   - Open Task Manager

**Expected:**
- Alarm windows stay on top
- Cannot easily dismiss
- Windows remains fullscreen

**Result:** ☐ Pass ☐ Fail

---

### 6. Shutdown Tests

⚠️ **WARNING**: These tests will shutdown your computer. Save all work first!

#### Test 6.1: Shutdown Execution (DISABLED MODE)
**Prerequisite:** `"shutdown_enabled": false` in config.json

**Steps:**
1. Insert unauthorized device
2. Wait through entire alarm sequence
3. DO NOT remove USB device

**Expected:**
- Alarm completes
- Countdown reaches 0
- No shutdown occurs (shutdown disabled)
- Alarm windows close

**Result:** ☐ Pass ☐ Fail

#### Test 6.2: Shutdown Execution (ENABLED MODE)
**Prerequisite:** 
- `"shutdown_enabled": true` in config.json
- All work saved
- Ready for computer to shutdown

**Steps:**
1. Insert unauthorized device
2. Wait through entire alarm sequence
3. DO NOT remove USB device
4. Observe countdown reach 0

**Expected:**
- Computer begins shutdown sequence
- Windows shutdown command executes
- Computer powers off

**Result:** ☐ Pass ☐ Fail

**Note:** After computer restarts, verify NSlocker auto-starts if configured.

---

### 7. Statistics Tests

#### Test 7.1: Statistics Update on Device Add
**Steps:**
1. Note current statistics
2. Add a new device
3. Check statistics

**Expected:**
- Total Devices increases by 1
- Active Devices increases by 1

**Result:** ☐ Pass ☐ Fail

#### Test 7.2: Statistics Update on Block/Unblock
**Steps:**
1. Block an active device
2. Check statistics
3. Unblock the device
4. Check statistics again

**Expected:**
- Active Devices decreases when blocked
- Blocked Devices increases when blocked
- Reverses when unblocked

**Result:** ☐ Pass ☐ Fail

#### Test 7.3: Unauthorized Attempt Logging
**Steps:**
1. Note current unauthorized attempts count
2. Insert unauthorized device
3. Remove it (cancel alarm)
4. Check statistics

**Expected:**
- Unauthorized Attempts increases by 1
- Last Attempt shows current timestamp
- Timestamp format: YYYY-MM-DD HH:MM:SS

**Result:** ☐ Pass ☐ Fail

---

### 8. Configuration Tests

#### Test 8.1: Config File Persistence
**Steps:**
1. Add several devices
2. Close NSlocker
3. Reopen NSlocker

**Expected:**
- All devices still in list
- Statistics preserved
- Settings unchanged

**Result:** ☐ Pass ☐ Fail

#### Test 8.2: Manual Config Edit
**Steps:**
1. Close NSlocker
2. Edit config.json (change a device name)
3. Reopen NSlocker

**Expected:**
- Changes reflected in UI
- No errors
- Application loads correctly

**Result:** ☐ Pass ☐ Fail

#### Test 8.3: Invalid Config Handling
**Steps:**
1. Close NSlocker
2. Corrupt config.json (invalid JSON)
3. Reopen NSlocker

**Expected:**
- Default config created
- Application starts without crash
- Previous data lost (expected)

**Result:** ☐ Pass ☐ Fail

#### Test 8.4: Settings Toggle
**Steps:**
1. Change settings in config.json:
   - Set alarm_enabled to false
2. Restart NSlocker
3. Insert unauthorized device

**Expected:**
- Alarm doesn't trigger (alarm disabled)
- Device still detected

**Result:** ☐ Pass ☐ Fail

---

### 9. Startup Tests

#### Test 9.1: Startup Registration
**Steps:**
1. Run register_startup.bat as Administrator
2. Check success message
3. Restart computer
4. Check system tray after startup

**Expected:**
- Success message shown
- NSlocker appears in tray after restart
- Runs as Administrator automatically

**Result:** ☐ Pass ☐ Fail

#### Test 9.2: Startup Unregistration
**Steps:**
1. Run uninstall_startup.bat
2. Restart computer
3. Check system tray

**Expected:**
- NSlocker does NOT auto-start
- Tray icon absent

**Result:** ☐ Pass ☐ Fail

---

### 10. Performance Tests

#### Test 10.1: Resource Usage
**Steps:**
1. Run NSlocker for 30 minutes
2. Monitor CPU and RAM usage in Task Manager

**Expected:**
- CPU: < 5% average
- RAM: < 100MB
- No memory leaks (stable over time)

**Result:** ☐ Pass ☐ Fail

#### Test 10.2: USB Detection Speed
**Steps:**
1. Insert USB device
2. Time from insertion to notification

**Expected:**
- Detection within 2-3 seconds
- Alarm triggers immediately after detection

**Result:** ☐ Pass ☐ Fail

#### Test 10.3: Long Running Stability
**Steps:**
1. Run NSlocker for 24 hours
2. Periodically insert/remove devices
3. Check for errors or crashes

**Expected:**
- No crashes
- Stable memory usage
- All features continue working

**Result:** ☐ Pass ☐ Fail

---

### 11. Edge Cases and Error Handling

#### Test 11.1: Rapid USB Insertion/Removal
**Steps:**
1. Quickly insert and remove USB device 5 times in 10 seconds

**Expected:**
- All insertions detected
- No crashes or errors
- Appropriate notifications

**Result:** ☐ Pass ☐ Fail

#### Test 11.2: Duplicate Device Addition
**Steps:**
1. Try to add the same device ID twice

**Expected:**
- Second addition succeeds (creates duplicate)
- OR: Warning about duplicate (preferred)

**Result:** ☐ Pass ☐ Fail

#### Test 11.3: Empty Device Name
**Steps:**
1. Add device with empty name field

**Expected:**
- Device added with default name "Unnamed Device"
- OR: Validation error requesting a name

**Result:** ☐ Pass ☐ Fail

#### Test 11.4: Very Long Device Name
**Steps:**
1. Add device with 200+ character name

**Expected:**
- Name accepted
- Displays correctly (truncated if needed)
- No UI breaking

**Result:** ☐ Pass ☐ Fail

#### Test 11.5: Config File Missing
**Steps:**
1. Close NSlocker
2. Delete config.json
3. Start NSlocker

**Expected:**
- New default config.json created
- Application starts normally
- Empty device list

**Result:** ☐ Pass ☐ Fail

#### Test 11.6: No USB Devices
**Steps:**
1. Remove all USB devices
2. Run NSlocker
3. Try to add device

**Expected:**
- "Get Connected Devices" shows empty list
- Can still add via manual entry
- No errors

**Result:** ☐ Pass ☐ Fail

---

### 12. Build and Packaging Tests

#### Test 12.1: Build from Source
**Steps:**
1. Run build.bat (or build.sh)
2. Check dist/ folder

**Expected:**
- NSlocker.exe created
- Single file executable
- File size reasonable (<100MB)

**Result:** ☐ Pass ☐ Fail

#### Test 12.2: Executable Runs Standalone
**Steps:**
1. Copy NSlocker.exe to fresh directory
2. Run it

**Expected:**
- Runs without Python installed
- Creates config.json
- All features work

**Result:** ☐ Pass ☐ Fail

#### Test 12.3: PyInstaller Spec File
**Steps:**
1. Build using: `pyinstaller nslocker.spec`
2. Test resulting executable

**Expected:**
- Build completes successfully
- Executable requests admin rights
- All dependencies included

**Result:** ☐ Pass ☐ Fail

---

## Test Results Summary

### Test Statistics
- Total Tests: 56
- Passed: ___
- Failed: ___
- Skipped: ___
- Pass Rate: ___%

### Critical Failures
(List any critical failures that prevent normal operation)

1. 
2. 
3. 

### Known Issues
(List known bugs or limitations)

1. 
2. 
3. 

### Testing Environment
- OS: Windows ___ (Build: _____)
- Python Version: ___
- Test Date: ___
- Tester: ___

---

## Regression Testing

When releasing updates, re-run these test categories:
- [ ] Installation Tests (Tests 1.1-1.3)
- [ ] Device Management Tests (Tests 3.1-3.6)
- [ ] USB Monitoring Tests (Tests 4.1-4.5)
- [ ] Alarm System Tests (Tests 5.1-5.5)
- [ ] Shutdown Test (Test 6.1 only, unless ready for shutdown)

---

## Automated Testing Notes

**Future Enhancements:**
- Create automated test suite using pytest
- Mock WMI for CI/CD pipeline
- Automated UI testing with PyAutoGUI
- Performance benchmarking scripts

**Challenges:**
- USB simulation difficult to automate
- Requires admin privileges
- Full alarm testing requires manual intervention

---

*NSlocker Testing Guide v1.0*
