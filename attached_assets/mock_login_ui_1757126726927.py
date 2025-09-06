"""
Mock Login UI for testing without Firebase - TEMPORARY VERSION
This allows you to test the UI and navigation without database connectivity.
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox, QStackedWidget, QFrame,
    QFormLayout, QSpacerItem, QSizePolicy
)
from PySide6.QtGui import QFont, QCursor
from PySide6.QtCore import Qt, QTimer

from styles import (
    COLORS, FONTS, DIMENSIONS, get_input_style, get_primary_button_style,
    get_secondary_button_style, get_text_button_style, get_toggle_button_style,
    get_card_style, get_status_label_style, get_label_style, get_divider_style
)
from app_constants import REGISTER_IDX, MAIN_APP_IDX, MEMBERSHIP_IDX

class MockLoginPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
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

        subtitle = QLabel("Sign in to your RBPK account (MOCK MODE)")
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
        username_label = QLabel("Username (use 'premium' or 'free')")
        username_label.setStyleSheet(get_label_style())
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Try: premium or free")
        self.username_input.setStyleSheet(get_input_style())
        self.username_input.setFixedHeight(DIMENSIONS['input_height'])
        username_layout.addWidget(username_label)
        username_layout.addWidget(self.username_input)

        # Password field
        password_layout = QVBoxLayout()
        password_layout.setSpacing(6)
        password_label = QLabel("Password (any password works)")
        password_label.setStyleSheet(get_label_style())
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter any password")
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

        self.login_btn = QPushButton("Sign In (Mock)")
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
        self.login_btn.clicked.connect(self.mock_login)
        self.show_password_btn.clicked.connect(self.toggle_password_visibility)
        self.register_btn.clicked.connect(self.go_to_register)
        self.forgot_password_btn.clicked.connect(self.forgot_password)
        self.password_input.returnPressed.connect(self.mock_login)
        self.username_input.returnPressed.connect(lambda: self.password_input.setFocus())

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

    def mock_login(self):
        """Mock login for testing navigation without database."""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username:
            self.update_status("Please enter a username", "warning")
            self.username_input.setFocus()
            return
            
        if not password:
            self.update_status("Please enter a password", "warning")
            self.password_input.setFocus()
            return

        self.update_status("Signing in...", "info", auto_clear=False)
        
        # Mock user data based on username
        if username.lower() == "premium":
            # Simulate premium user
            mock_user_data = {
                "membership": True,
                "email_app": "premium@test.com",
                "rbpk_username": "premium_user",
                "user_referral_code": "PREM1234",
                "referral_count": 5,
                "referred_by": None
            }
            self.redirect_to_main_app(username, mock_user_data)
        elif username.lower() == "free":
            # Simulate free user
            mock_user_data = {
                "membership": False,
                "email_app": "free@test.com",
                "rbpk_username": "free_user",
                "user_referral_code": "FREE5678",
                "referral_count": 2,
                "referred_by": None
            }
            self.redirect_to_membership(username, mock_user_data)
        else:
            # Default to free user for any other username
            mock_user_data = {
                "membership": False,
                "email_app": f"{username}@test.com",
                "rbpk_username": username,
                "user_referral_code": "TEST9999",
                "referral_count": 0,
                "referred_by": None
            }
            self.redirect_to_membership(username, mock_user_data)
        
        self.clear_fields()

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

    def clear_fields(self):
        """Enhanced field clearing."""
        self.username_input.clear()
        self.password_input.clear()
        self.show_password_btn.setChecked(False)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.show_password_btn.setText("👁 Show Password")
        self.update_status("", "info")
        self.username_input.setFocus()

    def go_to_register(self):
        """Navigate to registration page."""
        if self.stack:
            self.stack.setCurrentIndex(REGISTER_IDX)
            self.clear_fields()

    def forgot_password(self):
        """Enhanced forgot password dialog."""
        QMessageBox.information(
            self, 
            "Password Recovery", 
            "Password recovery will be available in the next update.\nFor immediate assistance, please contact support \n+92314573695."
        )

# Test the mock login page independently
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    mock_login = MockLoginPage()
    mock_login.setWindowTitle("RBPK - Mock Login")
    mock_login.setFixedSize(450, 700)
    mock_login.show()
    
    sys.exit(app.exec())