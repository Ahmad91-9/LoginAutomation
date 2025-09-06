"""
Automation Page UI for RBPK Application.
Full page implementation of the automation bot functionality.
"""

import sys
import os
import tempfile
import requests
import importlib.util
from datetime import datetime
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, 
    QHBoxLayout, QFrame, QScrollArea, QLineEdit, QProgressBar,
    QMessageBox, QFormLayout
)
from PySide6.QtGui import QFont, QCursor
from PySide6.QtCore import Qt, QTimer, QThread, Signal

from styles import (
    COLORS, FONTS, DIMENSIONS, get_primary_button_style, get_secondary_button_style,
    get_text_button_style, get_card_style, get_label_style, get_input_style,
    get_status_label_style
)
from app_constants import MAIN_APP_IDX, LOGIN_IDX

class ScriptDownloader(QThread):
    """Thread for downloading automation script from GitHub."""
    progress = Signal(int)
    finished = Signal(str)  # Emits file path on success
    error = Signal(str)     # Emits error message on failure
    
    def __init__(self, url, temp_dir):
        super().__init__()
        self.url = url
        self.temp_dir = temp_dir
        
    def run(self):
        try:
            self.progress.emit(10)
            response = requests.get(self.url, timeout=30)
            self.progress.emit(50)
            
            if response.status_code == 200:
                script_path = os.path.join(self.temp_dir, "rbpk_automation.py")
                with open(script_path, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                
                self.progress.emit(100)
                self.finished.emit(script_path)
            else:
                self.error.emit(f"Failed to download: HTTP {response.status_code}")
                
        except Exception as e:
            self.error.emit(f"Download error: {str(e)}")

class AutomationPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.username = None
        self.user_data = None
        self.temp_dir = None
        self.downloaded_scripts = []
        self.setup_ui()
        self.connect_signals()
        
        # Auto-clear status after 5 seconds
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(lambda: self.update_status(""))

    def setup_ui(self):
        """Setup the automation page UI."""
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(0)

        # Scroll area for content
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setFixedSize(410, 660)
        scroll_area.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: {COLORS['background']};
            }}
            QScrollBar:vertical {{
                background-color: {COLORS['background']};
                width: 12px;
                border-radius: 6px;
            }}
            QScrollBar::handle:vertical {{
                background-color: {COLORS['border']};
                border-radius: 6px;
                min-height: 20px;
            }}
            QScrollBar::handle:vertical:hover {{
                background-color: {COLORS['primary']};
            }}
        """)

        # Content widget
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(5, 10, 5, 20)
        content_layout.setSpacing(20)

        # Header section
        self.create_header_section(content_layout)
        
        # Automation form section
        self.create_automation_form(content_layout)
        
        # Progress section
        self.create_progress_section(content_layout)

        # Set content to scroll area
        scroll_area.setWidget(content_widget)

        # Center the scroll area
        main_layout.addWidget(scroll_area, 0, Qt.AlignCenter)
        self.setLayout(main_layout)

    def create_header_section(self, parent_layout):
        """Create the header section."""
        header_card = QFrame()
        header_card.setStyleSheet(get_card_style())
        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(25, 20, 25, 20)
        header_layout.setSpacing(15)

        # Navigation buttons
        nav_btn_layout = QHBoxLayout()
        self.back_btn = QPushButton("← Back to Dashboard")
        self.back_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.back_btn.setStyleSheet(get_text_button_style())
        self.back_btn.setFixedHeight(35)
        
        self.logout_btn = QPushButton("🚪 Logout")
        self.logout_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.logout_btn.setStyleSheet(get_text_button_style())
        self.logout_btn.setFixedHeight(35)
        
        nav_btn_layout.addWidget(self.back_btn)
        nav_btn_layout.addStretch()
        nav_btn_layout.addWidget(self.logout_btn)

        # Title
        title = QLabel("🤖 RBPK Automation Bot")
        title.setStyleSheet(f"{FONTS['title']} color: {COLORS['text']};")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Download and run the latest automation script from GitHub")
        subtitle.setStyleSheet(f"{FONTS['body']} color: {COLORS['text_light']};")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setWordWrap(True)

        header_layout.addLayout(nav_btn_layout)
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        parent_layout.addWidget(header_card)

    def create_automation_form(self, parent_layout):
        """Create the automation credentials form."""
        form_card = QFrame()
        form_card.setStyleSheet(get_card_style())
        form_layout = QVBoxLayout(form_card)
        form_layout.setContentsMargins(25, 20, 25, 20)
        form_layout.setSpacing(20)

        form_title = QLabel("🚀 Start Automation")
        form_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        form_layout.addWidget(form_title)

        # Credentials form
        credentials_layout = QVBoxLayout()
        credentials_layout.setSpacing(15)

        # Username field (auto-filled)
        username_layout = QVBoxLayout()
        username_layout.setSpacing(6)
        username_label = QLabel("RBPK Username:")
        username_label.setStyleSheet(get_label_style())
        self.username_field = QLineEdit()
        self.username_field.setReadOnly(True)
        self.username_field.setStyleSheet(get_input_style())
        self.username_field.setFixedHeight(DIMENSIONS['input_height'])
        username_layout.addWidget(username_label)
        username_layout.addWidget(self.username_field)

        # Password field
        password_layout = QVBoxLayout()
        password_layout.setSpacing(6)
        password_label = QLabel("Password:")
        password_label.setStyleSheet(get_label_style())
        self.password_field = QLineEdit()
        self.password_field.setEchoMode(QLineEdit.Password)
        self.password_field.setPlaceholderText("Enter your RBPK password")
        self.password_field.setStyleSheet(get_input_style())
        self.password_field.setFixedHeight(DIMENSIONS['input_height'])
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_field)

        # Show password toggle
        self.show_password_btn = QPushButton("👁 Show Password")
        self.show_password_btn.setCheckable(True)
        self.show_password_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.show_password_btn.setStyleSheet(get_text_button_style())
        self.show_password_btn.setFixedHeight(32)

        credentials_layout.addLayout(username_layout)
        credentials_layout.addLayout(password_layout)
        credentials_layout.addWidget(self.show_password_btn)

        # Start button
        self.start_btn = QPushButton("🚀 Download and Run Automation")
        self.start_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.start_btn.setStyleSheet(get_primary_button_style())
        self.start_btn.setFixedHeight(50)

        form_layout.addLayout(credentials_layout)
        form_layout.addWidget(self.start_btn)

        parent_layout.addWidget(form_card)

    def create_progress_section(self, parent_layout):
        """Create the progress tracking section."""
        progress_card = QFrame()
        progress_card.setStyleSheet(get_card_style())
        progress_layout = QVBoxLayout(progress_card)
        progress_layout.setContentsMargins(25, 20, 25, 20)
        progress_layout.setSpacing(15)

        progress_title = QLabel("📊 Progress")
        progress_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        progress_layout.addWidget(progress_title)

        # Progress bar (hidden by default)
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet(f"""
            QProgressBar {{
                border: 2px solid {COLORS['border']};
                border-radius: 8px;
                text-align: center;
                background-color: {COLORS['background']};
                font-weight: bold;
                height: 25px;
            }}
            QProgressBar::chunk {{
                background-color: {COLORS['primary']};
                border-radius: 6px;
            }}
        """)
        progress_layout.addWidget(self.progress_bar)

        # Status indicator
        self.status_frame = QFrame()
        status_layout = QHBoxLayout(self.status_frame)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(8)

        self.status_icon = QLabel()
        self.status_icon.setFixedSize(16, 16)
        self.status_label = QLabel("")
        self.status_label.setStyleSheet(get_status_label_style("info"))
        self.status_label.setVisible(False)
        self.status_label.setWordWrap(True)

        status_layout.addWidget(self.status_icon)
        status_layout.addWidget(self.status_label, 1)

        progress_layout.addWidget(self.status_frame)

        parent_layout.addWidget(progress_card)

    def connect_signals(self):
        """Connect all UI signals to their handlers."""
        self.back_btn.clicked.connect(self.go_back)
        self.logout_btn.clicked.connect(self.logout)
        self.start_btn.clicked.connect(self.start_automation)
        self.show_password_btn.clicked.connect(self.toggle_password_visibility)
        self.password_field.returnPressed.connect(self.start_automation)

    def set_current_user(self, username, user_data):
        """Set the current user data."""
        self.username = username
        self.user_data = user_data
        
        # Update username field
        rbpk_username = user_data.get('rbpk_username', username)
        self.username_field.setText(rbpk_username)

    def toggle_password_visibility(self):
        """Toggle password visibility."""
        is_visible = self.show_password_btn.isChecked()
        self.password_field.setEchoMode(QLineEdit.Normal if is_visible else QLineEdit.Password)
        self.show_password_btn.setText("👁‍🗨 Hide Password" if is_visible else "👁 Show Password")

    def update_status(self, message, status_type="info", auto_clear=True):
        """Update status message with auto-clear functionality."""
        if not message:
            self.status_label.setVisible(False)
            self.status_icon.setVisible(False)
            self.status_timer.stop()
            return
            
        self.status_label.setText(message)
        self.status_label.setStyleSheet(get_status_label_style(status_type))
        self.status_label.setVisible(True)
        
        # Icon mapping
        icon_map = {
            "success": "✅", 
            "error": "❌", 
            "warning": "⚠️", 
            "info": "ℹ️"
        }
        self.status_icon.setText(icon_map.get(status_type, "ℹ️"))
        self.status_icon.setVisible(True)
        
        if auto_clear:
            self.status_timer.start(5000)

    def start_automation(self):
        """Start the automation process."""
        if not self.user_data:
            self.update_status("Please log in first", "error")
            return
            
        password = self.password_field.text().strip()
        if not password:
            self.update_status("Please enter your RBPK password", "warning")
            self.password_field.setFocus()
            return

        rbpk_username = self.user_data.get('rbpk_username')
        if not rbpk_username:
            self.update_status("RBPK username not found in profile", "error")
            return

        # Disable UI during process
        self.start_btn.setEnabled(False)
        self.password_field.setEnabled(False)
        self.show_password_btn.setEnabled(False)
        
        # Setup temporary directory
        if not self.temp_dir:
            self.temp_dir = tempfile.mkdtemp(prefix="rbpk_automation_")

        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.update_status("Starting automation download...", "info", auto_clear=False)

        # GitHub URL for automation script
        github_url = "https://raw.githubusercontent.com/Ahmad91-9/rbpk-script/main/rbpk.py"
        
        # Start download thread
        self.downloader = ScriptDownloader(github_url, self.temp_dir)
        self.downloader.progress.connect(self.update_progress)
        self.downloader.finished.connect(self.on_download_finished)
        self.downloader.error.connect(self.on_download_error)
        self.downloader.start()

    def update_progress(self, value):
        """Update the progress bar."""
        self.progress_bar.setValue(value)

    def on_download_finished(self, script_path):
        """Handle successful script download."""
        self.progress_bar.setValue(100)
        self.update_status("✅ Script downloaded successfully! Running automation...", "success")
        
        try:
            # Load and execute the downloaded script
            spec = importlib.util.spec_from_file_location("rbpk_automation", script_path)
            automation_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(automation_module)
            
            # Run the automation with credentials
            if hasattr(automation_module, 'run_automation'):
                rbpk_username = self.user_data.get('rbpk_username')
                password = self.password_field.text().strip()
                automation_module.run_automation(rbpk_username, password)
                self.update_status("🎉 Automation completed successfully!", "success")
            else:
                self.update_status("❌ Invalid automation script format", "error")
                
        except Exception as e:
            self.update_status(f"❌ Automation execution failed: {str(e)}", "error")
        
        # Track downloaded script for cleanup
        self.downloaded_scripts.append(script_path)
        
        # Re-enable UI
        self.reset_ui()

    def on_download_error(self, error_message):
        """Handle download errors."""
        self.update_status(f"❌ Download failed: {error_message}", "error")
        self.reset_ui()

    def reset_ui(self):
        """Reset UI to initial state."""
        self.start_btn.setEnabled(True)
        self.password_field.setEnabled(True)
        self.show_password_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.password_field.clear()
        self.show_password_btn.setChecked(False)
        self.password_field.setEchoMode(QLineEdit.Password)
        self.show_password_btn.setText("👁 Show Password")

    def go_back(self):
        """Navigate back to main application with cleanup."""
        self.cleanup_downloaded_scripts()
        if self.stack:
            self.stack.setCurrentIndex(MAIN_APP_IDX)

    def logout(self):
        """Logout and return to login page with cleanup."""
        self.cleanup_downloaded_scripts()
        if self.stack:
            self.stack.setCurrentIndex(LOGIN_IDX)

    def cleanup_downloaded_scripts(self):
        """Clean up downloaded script files."""
        for script_path in self.downloaded_scripts:
            try:
                if os.path.exists(script_path):
                    os.remove(script_path)
            except Exception:
                pass
                
        if self.temp_dir and os.path.exists(self.temp_dir):
            try:
                os.rmdir(self.temp_dir)
            except Exception:
                pass