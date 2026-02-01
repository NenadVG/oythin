"""
NSlocker - USB Security Guard Application
A Windows desktop security application that monitors USB connections
and only allows pre-authorized devices.
"""

import sys
import json
import os
import time
import random
import wmi
import threading
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QListWidget, QLabel, 
                             QLineEdit, QDialog, QMessageBox, QSystemTrayIcon,
                             QMenu, QStatusBar, QInputDialog, QTextEdit, QListWidgetItem)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QObject, QThread
from PyQt6.QtGui import QIcon, QFont, QColor, QPalette, QPixmap, QPainter, QAction
import subprocess
import ctypes


# ==================== CONFIG MANAGER ====================
class ConfigManager:
    """Manages configuration storage and retrieval"""
    
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from JSON file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except:
                return self.get_default_config()
        return self.get_default_config()
    
    def get_default_config(self):
        """Return default configuration"""
        return {
            "authorized_devices": [],
            "statistics": {
                "total_devices": 0,
                "active_devices": 0,
                "blocked_devices": 0,
                "last_unauthorized_attempt": None,
                "unauthorized_attempts": 0
            },
            "settings": {
                "auto_start": True,
                "alarm_enabled": True,
                "shutdown_enabled": True
            }
        }
    
    def save_config(self):
        """Save configuration to JSON file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def add_device(self, device_id, device_name, status="Active"):
        """Add a new authorized device"""
        device = {
            "id": device_id,
            "name": device_name,
            "status": status,
            "added_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.config["authorized_devices"].append(device)
        self.update_statistics()
        return self.save_config()
    
    def remove_device(self, device_id):
        """Remove a device from authorized list"""
        self.config["authorized_devices"] = [
            d for d in self.config["authorized_devices"] if d["id"] != device_id
        ]
        self.update_statistics()
        return self.save_config()
    
    def toggle_device_status(self, device_id):
        """Toggle device between Active and Blocked"""
        for device in self.config["authorized_devices"]:
            if device["id"] == device_id:
                device["status"] = "Blocked" if device["status"] == "Active" else "Active"
                self.update_statistics()
                return self.save_config()
        return False
    
    def is_device_authorized(self, device_id):
        """Check if device is authorized and active"""
        for device in self.config["authorized_devices"]:
            if device["id"] == device_id:
                return device["status"] == "Active"
        return False
    
    def update_statistics(self):
        """Update statistics"""
        devices = self.config["authorized_devices"]
        self.config["statistics"]["total_devices"] = len(devices)
        self.config["statistics"]["active_devices"] = sum(
            1 for d in devices if d["status"] == "Active"
        )
        self.config["statistics"]["blocked_devices"] = sum(
            1 for d in devices if d["status"] == "Blocked"
        )
    
    def log_unauthorized_attempt(self):
        """Log an unauthorized access attempt"""
        self.config["statistics"]["last_unauthorized_attempt"] = \
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.config["statistics"]["unauthorized_attempts"] += 1
        self.save_config()


# ==================== USB MONITOR ====================
class USBMonitorSignals(QObject):
    """Signals for USB monitoring"""
    unauthorized_device = pyqtSignal(str)
    authorized_device = pyqtSignal(str)
    device_removed = pyqtSignal(str)


class USBMonitor(QThread):
    """Background thread for monitoring USB connections"""
    
    def __init__(self, config_manager):
        super().__init__()
        self.config_manager = config_manager
        self.signals = USBMonitorSignals()
        self.running = True
        self.current_devices = set()
        self.wmi = None
    
    def run(self):
        """Main monitoring loop"""
        try:
            self.wmi = wmi.WMI()
        except Exception as e:
            print(f"Error initializing WMI: {e}")
            return
        
        while self.running:
            try:
                self.check_usb_devices()
                time.sleep(2)  # Check every 2 seconds
            except Exception as e:
                print(f"Error in USB monitor: {e}")
                time.sleep(5)
    
    def check_usb_devices(self):
        """Check for USB device changes"""
        try:
            # Get currently connected USB devices
            usb_devices = set()
            for usb in self.wmi.Win32_USBHub():
                device_id = usb.DeviceID
                if device_id:
                    usb_devices.add(device_id)
            
            # Check for new devices
            new_devices = usb_devices - self.current_devices
            for device_id in new_devices:
                if self.config_manager.is_device_authorized(device_id):
                    self.signals.authorized_device.emit(device_id)
                else:
                    self.signals.unauthorized_device.emit(device_id)
            
            # Check for removed devices
            removed_devices = self.current_devices - usb_devices
            for device_id in removed_devices:
                self.signals.device_removed.emit(device_id)
            
            self.current_devices = usb_devices
            
        except Exception as e:
            print(f"Error checking USB devices: {e}")
    
    def stop(self):
        """Stop monitoring"""
        self.running = False


# ==================== MATRIX EFFECT WINDOW ====================
class MatrixWindow(QWidget):
    """Fullscreen window with Matrix falling characters effect"""
    
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | 
                          Qt.WindowType.FramelessWindowHint)
        self.showFullScreen()
        
        # Matrix effect setup
        self.columns = 100
        self.drops = [random.randint(0, 50) for _ in range(self.columns)]
        
        # Style
        self.setStyleSheet("background-color: black;")
        
        # Timer for animation
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(50)
        
        # Duration timer
        self.duration_timer = QTimer()
        self.duration_timer.timeout.connect(self.close)
        self.duration_timer.setSingleShot(True)
        self.duration_timer.start(5000)  # 5 seconds
    
    def paintEvent(self, event):
        """Draw Matrix effect"""
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(0, 0, 0))
        
        font = QFont("Consolas", 14)
        painter.setFont(font)
        
        width = self.width()
        height = self.height()
        column_width = width // self.columns
        
        for i in range(self.columns):
            # Random green shade
            green = random.randint(150, 255)
            painter.setPen(QColor(0, green, 0))
            
            # Character
            char = chr(random.randint(33, 126))
            x = i * column_width
            y = self.drops[i] * 20
            
            painter.drawText(x, y, char)
            
            # Reset drop if it goes off screen
            if y > height and random.random() > 0.95:
                self.drops[i] = 0
            
            self.drops[i] += 1


# ==================== COUNTDOWN WINDOW ====================
class CountdownWindow(QWidget):
    """Fullscreen countdown window with shutdown threat"""
    
    countdown_finished = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | 
                          Qt.WindowType.FramelessWindowHint)
        self.showFullScreen()
        
        # Setup UI
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Warning label
        self.warning_label = QLabel("⚠ UNAUTHORIZED USB DEVICE DETECTED ⚠")
        self.warning_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.warning_label.setStyleSheet("""
            color: red;
            font-size: 36px;
            font-weight: bold;
            margin-bottom: 50px;
        """)
        layout.addWidget(self.warning_label)
        
        # Countdown label
        self.countdown_label = QLabel("3")
        self.countdown_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.countdown_label.setStyleSheet("""
            color: red;
            font-size: 300px;
            font-weight: bold;
            font-family: Consolas;
        """)
        layout.addWidget(self.countdown_label)
        
        # Instruction label
        self.instruction_label = QLabel("REMOVE USB DEVICE NOW!")
        self.instruction_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.instruction_label.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
            margin-top: 50px;
        """)
        layout.addWidget(self.instruction_label)
        
        self.setLayout(layout)
        self.setStyleSheet("background-color: black;")
        
        # Countdown
        self.count = 3
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_countdown)
        self.timer.start(1000)  # 1 second intervals
        
        # Play alarm sound
        self.play_alarm()
    
    def play_alarm(self):
        """Play alarm sound"""
        try:
            import winsound
            # Play system exclamation sound repeatedly
            winsound.MessageBeep(winsound.MB_ICONHAND)
            
            # Schedule next beep
            QTimer.singleShot(500, self.play_alarm)
        except:
            pass
    
    def update_countdown(self):
        """Update countdown display"""
        self.count -= 1
        
        if self.count >= 0:
            self.countdown_label.setText(str(self.count))
            # Play beep
            try:
                import winsound
                winsound.MessageBeep(winsound.MB_ICONHAND)
            except:
                pass
        else:
            self.timer.stop()
            self.countdown_finished.emit()


# ==================== ADD DEVICE DIALOG ====================
class AddDeviceDialog(QDialog):
    """Dialog for adding new authorized devices"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Authorized USB Device")
        self.setModal(True)
        self.setMinimumWidth(500)
        
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Add New Authorized Device")
        title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(title)
        
        # Device ID input
        id_layout = QHBoxLayout()
        id_layout.addWidget(QLabel("Device ID:"))
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("Enter USB Device ID")
        id_layout.addWidget(self.id_input)
        layout.addLayout(id_layout)
        
        # Device Name input
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Device Name:"))
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter friendly name (e.g., My USB Drive)")
        name_layout.addWidget(self.name_input)
        layout.addLayout(name_layout)
        
        # Get from connected devices button
        self.get_connected_btn = QPushButton("Get from Connected Devices")
        self.get_connected_btn.clicked.connect(self.get_connected_devices)
        layout.addWidget(self.get_connected_btn)
        
        # Connected devices list
        self.devices_list = QListWidget()
        self.devices_list.setMaximumHeight(150)
        self.devices_list.itemClicked.connect(self.device_selected)
        layout.addWidget(self.devices_list)
        
        # Buttons
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Device")
        self.add_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.cancel_btn)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        # Load connected devices on startup
        self.get_connected_devices()
    
    def get_connected_devices(self):
        """Get list of currently connected USB devices"""
        self.devices_list.clear()
        try:
            c = wmi.WMI()
            for usb in c.Win32_USBHub():
                device_id = usb.DeviceID
                device_name = usb.Name or "Unknown Device"
                item_text = f"{device_name} - ID: {device_id}"
                item = QListWidgetItem(item_text)
                item.setData(Qt.ItemDataRole.UserRole, device_id)
                self.devices_list.addItem(item)
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to get USB devices: {e}")
    
    def device_selected(self, item):
        """Handle device selection from list"""
        device_id = item.data(Qt.ItemDataRole.UserRole)
        self.id_input.setText(device_id)
    
    def get_device_info(self):
        """Return entered device information"""
        return {
            "id": self.id_input.text().strip(),
            "name": self.name_input.text().strip() or "Unnamed Device"
        }


# ==================== MAIN WINDOW ====================
class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self, config_manager, usb_monitor):
        super().__init__()
        self.config_manager = config_manager
        self.usb_monitor = usb_monitor
        self.alarm_active = False
        self.current_unauthorized_device = None
        
        self.setWindowTitle("NSlocker - USB Security Guard")
        self.setMinimumSize(900, 600)
        
        # Apply dark theme
        self.apply_theme()
        
        # Setup UI
        self.setup_ui()
        
        # Setup system tray
        self.setup_tray()
        
        # Connect USB monitor signals
        self.usb_monitor.signals.unauthorized_device.connect(self.handle_unauthorized_device)
        self.usb_monitor.signals.authorized_device.connect(self.handle_authorized_device)
        self.usb_monitor.signals.device_removed.connect(self.handle_device_removed)
        
        # Start minimized to tray
        self.hide()
    
    def apply_theme(self):
        """Apply dark security agency theme"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1a1a1a;
                color: #ffffff;
            }
            QWidget {
                background-color: #1a1a1a;
                color: #ffffff;
            }
            QPushButton {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #404040;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #404040;
            }
            QPushButton:pressed {
                background-color: #1a1a1a;
            }
            QListWidget {
                background-color: #2d2d2d;
                border: 1px solid #404040;
                color: #ffffff;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #404040;
            }
            QListWidget::item:selected {
                background-color: #404040;
            }
            QLabel {
                color: #ffffff;
            }
            QLineEdit {
                background-color: #2d2d2d;
                border: 1px solid #404040;
                color: #ffffff;
                padding: 6px;
                border-radius: 3px;
            }
            QStatusBar {
                background-color: #0d0d0d;
                color: #00ff00;
                border-top: 1px solid #404040;
            }
            QTextEdit {
                background-color: #2d2d2d;
                border: 1px solid #404040;
                color: #ffffff;
            }
        """)
    
    def setup_ui(self):
        """Setup user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout()
        
        # Left panel - Device list and controls
        left_panel = QVBoxLayout()
        
        # Title
        title = QLabel("Authorized USB Devices")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        left_panel.addWidget(title)
        
        # Device list
        self.device_list = QListWidget()
        self.device_list.setMinimumWidth(400)
        left_panel.addWidget(self.device_list)
        
        # Control buttons
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Device")
        self.add_btn.clicked.connect(self.add_device)
        self.toggle_btn = QPushButton("Block/Unblock")
        self.toggle_btn.clicked.connect(self.toggle_device)
        self.delete_btn = QPushButton("Delete")
        self.delete_btn.clicked.connect(self.delete_device)
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(self.refresh_device_list)
        
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.toggle_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.refresh_btn)
        left_panel.addLayout(btn_layout)
        
        main_layout.addLayout(left_panel, 2)
        
        # Right panel - Statistics
        right_panel = QVBoxLayout()
        
        stats_title = QLabel("Statistics")
        stats_title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        right_panel.addWidget(stats_title)
        
        self.stats_widget = QTextEdit()
        self.stats_widget.setReadOnly(True)
        self.stats_widget.setMaximumWidth(350)
        right_panel.addWidget(self.stats_widget)
        
        main_layout.addLayout(right_panel, 1)
        
        central_widget.setLayout(main_layout)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.update_status_bar()
        
        # Menu bar
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close_application)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        show_log_action = QAction("Show Log", self)
        show_log_action.triggered.connect(self.show_log)
        view_menu.addAction(show_log_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        # Initial refresh
        self.refresh_device_list()
        self.update_statistics()
    
    def setup_tray(self):
        """Setup system tray icon"""
        self.tray_icon = QSystemTrayIcon(self)
        
        # Create icon (simple colored square)
        pixmap = QPixmap(32, 32)
        pixmap.fill(QColor(0, 0, 0))
        painter = QPainter(pixmap)
        painter.setPen(QColor(255, 255, 255))
        font = QFont("Arial", 16, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "NS")
        painter.end()
        
        self.tray_icon.setIcon(QIcon(pixmap))
        
        # Tray menu
        tray_menu = QMenu()
        show_action = QAction("Show NSlocker", self)
        show_action.triggered.connect(self.show)
        settings_action = QAction("Settings", self)
        settings_action.triggered.connect(self.show)
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close_application)
        
        tray_menu.addAction(show_action)
        tray_menu.addAction(settings_action)
        tray_menu.addSeparator()
        tray_menu.addAction(exit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self.tray_icon_activated)
        self.tray_icon.show()
    
    def tray_icon_activated(self, reason):
        """Handle tray icon activation"""
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.show()
            self.activateWindow()
    
    def add_device(self):
        """Add new authorized device"""
        dialog = AddDeviceDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            device_info = dialog.get_device_info()
            if device_info["id"]:
                if self.config_manager.add_device(device_info["id"], device_info["name"]):
                    self.refresh_device_list()
                    self.update_statistics()
                    QMessageBox.information(self, "Success", "Device added successfully!")
                else:
                    QMessageBox.warning(self, "Error", "Failed to add device.")
            else:
                QMessageBox.warning(self, "Error", "Device ID cannot be empty.")
    
    def toggle_device(self):
        """Toggle selected device status"""
        current_item = self.device_list.currentItem()
        if current_item:
            device_id = current_item.data(Qt.ItemDataRole.UserRole)
            if self.config_manager.toggle_device_status(device_id):
                self.refresh_device_list()
                self.update_statistics()
    
    def delete_device(self):
        """Delete selected device"""
        current_item = self.device_list.currentItem()
        if current_item:
            device_id = current_item.data(Qt.ItemDataRole.UserRole)
            reply = QMessageBox.question(self, "Confirm Delete",
                                        "Are you sure you want to delete this device?",
                                        QMessageBox.StandardButton.Yes | 
                                        QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                if self.config_manager.remove_device(device_id):
                    self.refresh_device_list()
                    self.update_statistics()
    
    def refresh_device_list(self):
        """Refresh the device list display"""
        self.device_list.clear()
        for device in self.config_manager.config["authorized_devices"]:
            status_color = "🟢" if device["status"] == "Active" else "🔴"
            item_text = f"{status_color} {device['name']} - {device['status']}\nID: {device['id']}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.ItemDataRole.UserRole, device["id"])
            self.device_list.addItem(item)
    
    def update_statistics(self):
        """Update statistics display"""
        stats = self.config_manager.config["statistics"]
        stats_text = f"""
<b>Total Devices:</b> {stats['total_devices']}<br>
<b>Active Devices:</b> <span style='color: #00ff00;'>{stats['active_devices']}</span><br>
<b>Blocked Devices:</b> <span style='color: #ff0000;'>{stats['blocked_devices']}</span><br>
<br>
<b>Unauthorized Attempts:</b> <span style='color: #ff0000;'>{stats['unauthorized_attempts']}</span><br>
<b>Last Attempt:</b> {stats['last_unauthorized_attempt'] or 'None'}<br>
        """
        self.stats_widget.setHtml(stats_text)
    
    def update_status_bar(self):
        """Update status bar"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.status_bar.showMessage(f"NSlocker Active | Last scan: {timestamp}")
        QTimer.singleShot(5000, self.update_status_bar)
    
    def show_log(self):
        """Show application log"""
        QMessageBox.information(self, "Log", "Log feature coming soon...")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
        <h2>NSlocker v1.0</h2>
        <p><b>USB Security Guard Application</b></p>
        <p>Protects your system by monitoring USB connections<br>
        and blocking unauthorized devices.</p>
        <p>© 2024 NSlocker Security</p>
        """
        QMessageBox.about(self, "About NSlocker", about_text)
    
    def handle_unauthorized_device(self, device_id):
        """Handle unauthorized USB device detection"""
        if self.alarm_active:
            return
        
        self.current_unauthorized_device = device_id
        self.alarm_active = True
        
        # Log attempt
        self.config_manager.log_unauthorized_attempt()
        self.update_statistics()
        
        # Show tray notification
        self.tray_icon.showMessage(
            "⚠ Security Alert",
            "Unauthorized USB device detected!",
            QSystemTrayIcon.MessageIcon.Critical,
            3000
        )
        
        # Start alarm sequence
        self.start_alarm_sequence()
    
    def handle_authorized_device(self, device_id):
        """Handle authorized USB device detection"""
        # Find device name
        device_name = "Unknown Device"
        for device in self.config_manager.config["authorized_devices"]:
            if device["id"] == device_id:
                device_name = device["name"]
                break
        
        # Silent notification
        self.tray_icon.showMessage(
            "USB Device Connected",
            f"Authorized device: {device_name}",
            QSystemTrayIcon.MessageIcon.Information,
            2000
        )
    
    def handle_device_removed(self, device_id):
        """Handle USB device removal"""
        # If this was the unauthorized device, cancel alarm
        if self.alarm_active and device_id == self.current_unauthorized_device:
            self.cancel_alarm()
    
    def start_alarm_sequence(self):
        """Start the alarm sequence"""
        # Phase 1: Matrix effect (5 seconds)
        self.matrix_window = MatrixWindow()
        self.matrix_window.show()
        
        # Phase 2: Countdown (after Matrix finishes)
        QTimer.singleShot(5000, self.show_countdown)
    
    def show_countdown(self):
        """Show countdown window"""
        if not self.alarm_active:
            return
        
        self.countdown_window = CountdownWindow()
        self.countdown_window.countdown_finished.connect(self.execute_shutdown)
        self.countdown_window.show()
    
    def execute_shutdown(self):
        """Execute system shutdown"""
        if self.config_manager.config["settings"]["shutdown_enabled"]:
            try:
                # Windows shutdown command
                subprocess.run(["shutdown", "/s", "/t", "0"], shell=True)
            except Exception as e:
                print(f"Shutdown failed: {e}")
        
        self.alarm_active = False
    
    def cancel_alarm(self):
        """Cancel alarm sequence"""
        self.alarm_active = False
        self.current_unauthorized_device = None
        
        # Close alarm windows
        if hasattr(self, 'matrix_window'):
            self.matrix_window.close()
        if hasattr(self, 'countdown_window'):
            self.countdown_window.close()
        
        # Show notification
        self.tray_icon.showMessage(
            "Alarm Cancelled",
            "USB device was removed. Alarm cancelled.",
            QSystemTrayIcon.MessageIcon.Information,
            2000
        )
    
    def closeEvent(self, event):
        """Handle window close event"""
        event.ignore()
        self.hide()
    
    def close_application(self):
        """Close the application completely"""
        reply = QMessageBox.question(self, "Exit NSlocker",
                                    "Are you sure you want to exit NSlocker?\n"
                                    "Your system will no longer be protected.",
                                    QMessageBox.StandardButton.Yes | 
                                    QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.usb_monitor.stop()
            self.usb_monitor.wait()
            QApplication.quit()


# ==================== MAIN APPLICATION ====================
def main():
    """Main application entry point"""
    
    # Check for admin privileges (Windows)
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        if not is_admin:
            QMessageBox.critical(None, "Admin Required",
                               "NSlocker requires administrator privileges to monitor USB devices.\n"
                               "Please run as administrator.")
            return
    except:
        pass
    
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    # Initialize config manager
    config_manager = ConfigManager()
    
    # Initialize USB monitor
    usb_monitor = USBMonitor(config_manager)
    usb_monitor.start()
    
    # Create and show main window
    window = MainWindow(config_manager, usb_monitor)
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
