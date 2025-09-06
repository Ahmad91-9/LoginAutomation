"""
Enhanced Login UI for the RBPK application.
Optimized for fixed window dimensions with perfect spacing and modern design.
"""

import sys
import hashlib
import socket
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox, QStackedWidget, QFrame,
    QFormLayout, QSpacerItem, QSizePolicy
)
from PySide6.QtGui import QFont, QCursor
from PySide6.QtCore import Qt, QTimer

import firebase_admin
from firebase_admin import credentials, firestore

# Import enhanced styles
from styles import (
    COLORS, FONTS, DIMENSIONS, get_input_style, get_primary_button_style,
    get_secondary_button_style, get_text_button_style, get_toggle_button_style,
    get_card_style, get_status_label_style, get_label_style, get_divider_style
)

# Import constants for navigation
from app_constants import REGISTER_IDX, MAIN_APP_IDX, MEMBERSHIP_IDX

# Enhanced internet connectivity check
def check_internet(host="8.8.8.8", port=53, timeout=3):
    """Check internet connectivity with enhanced error handling."""
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except Exception:
        return False

# Enhanced Firebase initialization
def initialize_firebase():
    """Initialize Firebase with better error handling."""
    try:
        if not firebase_admin._apps:
            cred = credentials.Certificate("serviceAccountKey.json")
            firebase_admin.initialize_app(cred)
        return firestore.client()
    except Exception as e:
        print(f"Firebase initialization error: {e}")
        return None

class LoginPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.db = initialize_firebase()
        self.setup_ui()
        self.connect_signals()
        
        # Auto-clear status after 5 seconds
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(lambda: self.update_status(""))
    
    def setup_ui(self):
        """Setup the enhanced login UI with perfect dimensions."""
        # Main layout with precise margins
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 25, 20, 25)
        main_layout.setSpacing(0)

        # Card container with perfect sizing
        self.card = QFrame()
        self.card.setStyleSheet(get_card_style())
        self.card.setFixedSize(410, 650)
        
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(DIMENSIONS['card_padding'], 30, DIMENSIONS['card_padding'], 30)
        card_layout.setSpacing(20)

        # Header section
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)
        
        title = QLabel("Welcome Back")
        title.setStyleSheet(f"{FONTS['title']} color: {COLORS['text']};")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Sign in to your RBPK account")
        subtitle.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text_light']};")
        subtitle.setAlignment(Qt.AlignCenter)

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        # Form section with perfect spacing
        form_layout = QVBoxLayout()
        form_layout.setSpacing(DIMENSIONS['form_spacing'])

        # Username field
        username_layout = QVBoxLayout()
        username_layout.setSpacing(6)
        username_label = QLabel("Username")
        username_label.setStyleSheet(get_label_style())
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setStyleSheet(get_input_style())
        self.username_input.setFixedHeight(DIMENSIONS['input_height'])
        username_layout.addWidget(username_label)
        username_layout.addWidget(self.username_input)

        # Password field
        password_layout = QVBoxLayout()
        password_layout.setSpacing(6)
        password_label = QLabel("Password")
        password_label.setStyleSheet(get_label_style())
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet(get_input_style())
        self.password_input.setFixedHeight(DIMENSIONS['input_height'])
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_input)

        # Show password toggle
        self.show_password_btn = QPushButton("👁 Show Password")
        self.show_password_btn.setCheckable(True)
        self.show_password_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.show_password_btn.setStyleSheet(get_toggle_button_style())
        self.show_password_btn.setFixedHeight(32)

        form_layout.addLayout(username_layout)
        form_layout.addLayout(password_layout)
        form_layout.addWidget(self.show_password_btn)

        # Status indicator
        self.status_frame = QFrame()
        status_layout = QHBoxLayout(self.status_frame)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(8)

        self.status_icon = QLabel()
        self.status_icon.setFixedSize(16, 16)
        self.status_icon.setStyleSheet("font-weight: bold;")

        self.status_label = QLabel("")
        self.status_label.setStyleSheet(get_status_label_style("info"))
        self.status_label.setVisible(False)
        self.status_label.setWordWrap(True)

        status_layout.addWidget(self.status_icon)
        status_layout.addWidget(self.status_label, 1)

        # Buttons section
        buttons_layout = QVBoxLayout()
        buttons_layout.setSpacing(12)

        self.login_btn = QPushButton("Sign In")
        self.login_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.login_btn.setStyleSheet(get_primary_button_style())
        self.login_btn.setFixedHeight(DIMENSIONS['button_height'])

        self.forgot_password_btn = QPushButton("Forgot your password?")
        self.forgot_password_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.forgot_password_btn.setStyleSheet(get_text_button_style())

        buttons_layout.addWidget(self.login_btn)
        buttons_layout.addWidget(self.forgot_password_btn, 0, Qt.AlignCenter)

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setFrameShadow(QFrame.Sunken)
        divider.setStyleSheet(get_divider_style())

        # Register link
        self.register_btn = QPushButton("New to RBPK? Create an account")
        self.register_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.register_btn.setStyleSheet(get_text_button_style())

        # Add all sections to card layout
        card_layout.addLayout(header_layout)
        card_layout.addSpacing(20)
        card_layout.addLayout(form_layout)
        card_layout.addWidget(self.status_frame)
        card_layout.addSpacing(10)
        card_layout.addLayout(buttons_layout)
        card_layout.addWidget(divider)
        card_layout.addWidget(self.register_btn, 0, Qt.AlignCenter)
        card_layout.addStretch()

        # Center the card
        main_layout.addWidget(self.card, 0, Qt.AlignCenter)
        self.setLayout(main_layout)

    def connect_signals(self):
        """Connect all UI signals to their handlers."""
        self.login_btn.clicked.connect(self._wrap_block_ui(self.login))
        self.show_password_btn.clicked.connect(self.toggle_password_visibility)
        self.register_btn.clicked.connect(self.go_to_register)
        self.forgot_password_btn.clicked.connect(self.forgot_password)
        self.password_input.returnPressed.connect(self._wrap_block_ui(self.login))
        self.username_input.returnPressed.connect(lambda: self.password_input.setFocus())

    def _wrap_block_ui(self, func):
        """Wrapper to block UI during operations."""
        def wrapper():
            self.setDisabled(True)
            QApplication.processEvents()
            try:
                func()
            finally:
                self.setDisabled(False)
        return wrapper

    def update_status(self, message, status_type="info", auto_clear=True):
        """Enhanced status update with auto-clear functionality."""
        if not message:
            self.status_label.setVisible(False)
            self.status_icon.setVisible(False)
            self.status_timer.stop()
            return
            
        self.status_label.setText(message)
        self.status_label.setStyleSheet(get_status_label_style(status_type))
        self.status_label.setVisible(True)
        
        # Icon mapping with emojis
        icon_map = {
            "success": "✅", 
            "error": "❌", 
            "warning": "⚠️", 
            "info": "ℹ️"
        }
        self.status_icon.setText(icon_map.get(status_type, "ℹ️"))
        self.status_icon.setVisible(True)
        
        if auto_clear:
            self.status_timer.start(5000)  # Clear after 5 seconds

    def toggle_password_visibility(self):
        """Enhanced password visibility toggle."""
        is_visible = self.show_password_btn.isChecked()
        self.password_input.setEchoMode(QLineEdit.Normal if is_visible else QLineEdit.Password)
        self.show_password_btn.setText("👁‍🗨 Hide Password" if is_visible else "👁 Show Password")

    def login(self):
        """Enhanced login process with better validation."""
        if not check_internet():
            self.update_status("❌ No internet connection available", "error")
            return

        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        # Enhanced validation
        if not username:
            self.update_status("Please enter your username", "warning")
            self.username_input.setFocus()
            return
            
        if not password:
            self.update_status("Please enter your password", "warning")
            self.password_input.setFocus()
            return

        if len(username) < 3:
            self.update_status("Username must be at least 3 characters", "warning")
            return

        self.update_status("Signing in...", "info", auto_clear=False)
        
        try:
            if not self.db:
                self.update_status("Database connection failed", "error")
                return
                
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            user_doc = self.db.collection("users").document(username).get()
            
            if not user_doc.exists:
                self.update_status("User not found. Please check your username.", "error")
                return
            
            user_data = user_doc.to_dict()
            stored_password = user_data.get("password_app")
            
            if hashed_password != stored_password:
                self.update_status("Incorrect password. Please try again.", "error")
                return
            
            # Success - redirect based on membership status
            self.update_status("Login successful! Welcome back.", "success")
            membership_status = user_data.get("membership", False)
            
            if membership_status:
                # User has premium membership - go to main app
                self.redirect_to_main_app(username, user_data)
            else:
                # User has free account - go to membership page
                self.redirect_to_membership(username, user_data)
            
            self.clear_fields()
            
        except Exception as e:
            self.update_status(f"Login failed: {str(e)}", "error")

    def clear_fields(self):
        """Enhanced field clearing."""
        self.username_input.clear()
        self.password_input.clear()
        self.show_password_btn.setChecked(False)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.show_password_btn.setText("👁 Show Password")
        self.update_status("", "info")
        self.username_input.setFocus()

    def redirect_to_main_app(self, username, user_data):
        """Redirect premium user to main application."""
        if self.stack:
            # Get the main app page and set user data
            main_app_page = self.stack.widget(MAIN_APP_IDX)
            if hasattr(main_app_page, 'set_current_user'):
                main_app_page.set_current_user(username, user_data)
            
            # Show success message
            QMessageBox.information(
                self, 
                "🎉 Welcome Premium User!", 
                f"Welcome back, {username}!\n\n✅ Premium membership detected\n🚀 Redirecting to main application..."
            )
            
            # Redirect to main app
            QTimer.singleShot(1000, lambda: self.stack.setCurrentIndex(MAIN_APP_IDX))

    def redirect_to_membership(self, username, user_data):
        """Redirect free user to membership page."""
        if self.stack:
            # Get the membership page and set user data
            membership_page = self.stack.widget(MEMBERSHIP_IDX)
            if hasattr(membership_page, 'set_current_user'):
                membership_page.set_current_user(username, user_data)
            
            # Show informational message
            QMessageBox.information(
                self, 
                "🔓 Free Account Detected", 
                f"Welcome, {username}!\n\n🆓 You're using a free account\n⭐ Upgrade to unlock premium features\n\n➡️ Redirecting to membership options..."
            )
            
            # Redirect to membership page
            QTimer.singleShot(1000, lambda: self.stack.setCurrentIndex(MEMBERSHIP_IDX))

    def go_to_register(self):
        """Navigate to registration page."""
        if self.stack:
            self.stack.setCurrentIndex(REGISTER_IDX)  # Switch to register page
            # Clear fields when switching
            self.clear_fields()

    def forgot_password(self):
        """Enhanced forgot password dialog."""
        QMessageBox.information(
            self, 
            "Password Recovery", 
            "Password recovery will be available in the next update.\n\nFor immediate assistance, please contact support."
        )

# Test the login page independently
if __name__ == "__main__":
    if not check_internet():
        print("❌ No internet connection. App will not start.")
        sys.exit(1)

    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    login_page = LoginPage()
    login_page.setWindowTitle("RBPK - Login")
    login_page.setFixedSize(450, 700)
    login_page.show()
    
    sys.exit(app.exec())