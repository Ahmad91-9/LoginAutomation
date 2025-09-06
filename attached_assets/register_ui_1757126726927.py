"""
Enhanced Registration UI for RBPK Application.
Includes referral field, perfect sizing, modern styling, and comprehensive validation.
"""

import sys
import socket
import random
import smtplib
import hashlib
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox, QStackedWidget, QFrame,
    QScrollArea
)
from PySide6.QtGui import QFont, QCursor
from PySide6.QtCore import Qt, QTimer

import firebase_admin
from firebase_admin import credentials, firestore

from styles import (
    COLORS, FONTS, DIMENSIONS, get_input_style, get_primary_button_style,
    get_secondary_button_style, get_text_button_style, get_toggle_button_style,
    get_card_style, get_status_label_style, get_label_style, get_divider_style
)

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

# Enhanced email configuration
EMAIL_ADDRESS = "rbpk.order.bot@gmail.com"
EMAIL_PASSWORD = "qysfcxkkwmkhasoy"

def send_email(receiver_email, code):
    """Enhanced email sending with better formatting."""
    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = receiver_email
    msg["Subject"] = "🔐 RBPK Email Verification Code"

    body = f"""
    <html>
    <head>
        <style>
            body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 20px; }}
            .container {{ max-width: 600px; margin: 0 auto; background: #f8f9fa; padding: 30px; border-radius: 10px; }}
            .header {{ text-align: center; color: #2E86AB; margin-bottom: 30px; }}
            .code {{ font-size: 32px; color: #2E86AB; text-align: center; background: white; padding: 20px; border-radius: 8px; margin: 20px 0; letter-spacing: 3px; }}
            .footer {{ color: #6c757d; font-size: 14px; text-align: center; margin-top: 30px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>🎉 Welcome to RBPK!</h2>
                <p>Your verification code is ready</p>
            </div>
            <div class="code">{code}</div>
            <p>Enter this 6-digit code in the RBPK application to verify your email address.</p>
            <p><strong>This code expires in 10 minutes.</strong></p>
            <div class="footer">
                <p>If you didn't request this code, please ignore this email.</p>
                <p>© RBPK Authentication System</p>
            </div>
        </div>
    </body>
    </html>
    """
    msg.attach(MIMEText(body, "html"))
    
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, receiver_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print("❌ Email sending failed:", e)
        return False

def generate_unique_referral_code():
    """Generate a unique 8-character referral code."""
    import string
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choice(characters) for _ in range(8))

class RegisterPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.generated_code = None
        self.code_expiry = None
        self.email_verified = False
        self.db = initialize_firebase()
        self.setup_ui()
        self.connect_signals()
        
        # Auto-clear status after 5 seconds
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(lambda: self.update_status(""))

    def setup_ui(self):
        """Setup the enhanced registration UI with perfect dimensions and scrolling."""
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(0)

        # Scroll area for the form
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
                background-color: {COLORS['primary_light']};
            }}
        """)

        # Content widget for scroll area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # Card container
        self.card = QFrame()
        self.card.setStyleSheet(get_card_style())
        self.card.setFixedWidth(380)
        
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(DIMENSIONS['card_padding'], 25, DIMENSIONS['card_padding'], 25)
        card_layout.setSpacing(18)

        # Header section
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)
        
        title = QLabel("Create Account")
        title.setStyleSheet(f"{FONTS['title']} color: {COLORS['text']};")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Join RBPK to get started")
        subtitle.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text_light']};")
        subtitle.setAlignment(Qt.AlignCenter)

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        # Form section with perfect spacing
        form_layout = QVBoxLayout()
        form_layout.setSpacing(DIMENSIONS['form_spacing'])

        # Username field
        username_layout = QVBoxLayout()
        username_layout.setSpacing(4)
        username_label = QLabel("Username")
        username_label.setStyleSheet(get_label_style())
        self.app_username = QLineEdit()
        self.app_username.setPlaceholderText("Choose a username")
        self.app_username.setStyleSheet(get_input_style())
        self.app_username.setFixedHeight(DIMENSIONS['input_height'])
        username_layout.addWidget(username_label)
        username_layout.addWidget(self.app_username)

        # Password field
        password_layout = QVBoxLayout()
        password_layout.setSpacing(4)
        password_label = QLabel("Password")
        password_label.setStyleSheet(get_label_style())
        self.app_password = QLineEdit()
        self.app_password.setPlaceholderText("Create a password")
        self.app_password.setEchoMode(QLineEdit.Password)
        self.app_password.setStyleSheet(get_input_style())
        self.app_password.setFixedHeight(DIMENSIONS['input_height'])
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.app_password)

        # Confirm password field
        confirm_password_layout = QVBoxLayout()
        confirm_password_layout.setSpacing(4)
        confirm_password_label = QLabel("Confirm Password")
        confirm_password_label.setStyleSheet(get_label_style())
        self.confirm_password = QLineEdit()
        self.confirm_password.setPlaceholderText("Confirm your password")
        self.confirm_password.setEchoMode(QLineEdit.Password)
        self.confirm_password.setStyleSheet(get_input_style())
        self.confirm_password.setFixedHeight(DIMENSIONS['input_height'])
        confirm_password_layout.addWidget(confirm_password_label)
        confirm_password_layout.addWidget(self.confirm_password)

        # Show password toggle
        self.show_password_btn = QPushButton("👁 Show Passwords")
        self.show_password_btn.setCheckable(True)
        self.show_password_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.show_password_btn.setStyleSheet(get_toggle_button_style())
        self.show_password_btn.setFixedHeight(28)

        # Email field with get code button
        email_layout = QVBoxLayout()
        email_layout.setSpacing(4)
        email_label = QLabel("Email Address")
        email_label.setStyleSheet(get_label_style())
        email_row = QHBoxLayout()
        email_row.setSpacing(8)
        self.app_email = QLineEdit()
        self.app_email.setPlaceholderText("Enter your email")
        self.app_email.setStyleSheet(get_input_style())
        self.app_email.setFixedHeight(DIMENSIONS['input_height'])
        self.get_code_btn = QPushButton("Get Code")
        self.get_code_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.get_code_btn.setStyleSheet(get_primary_button_style())
        self.get_code_btn.setFixedSize(100, DIMENSIONS['input_height'])
        email_row.addWidget(self.app_email, 3)
        email_row.addWidget(self.get_code_btn, 1)
        email_layout.addWidget(email_label)
        email_layout.addLayout(email_row)

        # Verification code field
        verify_layout = QVBoxLayout()
        verify_layout.setSpacing(4)
        verify_label = QLabel("Verification Code")
        verify_label.setStyleSheet(get_label_style())
        verify_row = QHBoxLayout()
        verify_row.setSpacing(8)
        self.verify_code_input = QLineEdit()
        self.verify_code_input.setPlaceholderText("Enter 6-digit code")
        self.verify_code_input.setStyleSheet(get_input_style())
        self.verify_code_input.setFixedHeight(DIMENSIONS['input_height'])
        self.verify_code_input.setMaxLength(6)
        self.verify_email_btn = QPushButton("Verify")
        self.verify_email_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.verify_email_btn.setStyleSheet(get_secondary_button_style())
        self.verify_email_btn.setFixedSize(100, DIMENSIONS['input_height'])
        verify_row.addWidget(self.verify_code_input, 3)
        verify_row.addWidget(self.verify_email_btn, 1)
        verify_layout.addWidget(verify_label)
        verify_layout.addLayout(verify_row)

        # RBPK Username field
        rbpk_username_layout = QVBoxLayout()
        rbpk_username_layout.setSpacing(4)
        rbpk_username_label = QLabel("RBPK Username")
        rbpk_username_label.setStyleSheet(get_label_style())
        self.rbpk_username = QLineEdit()
        self.rbpk_username.setPlaceholderText("Enter your RBPK username")
        self.rbpk_username.setStyleSheet(get_input_style())
        self.rbpk_username.setFixedHeight(DIMENSIONS['input_height'])
        rbpk_username_layout.addWidget(rbpk_username_label)
        rbpk_username_layout.addWidget(self.rbpk_username)

        # NEW: Referral Code field (unique for every user)
        referral_layout = QVBoxLayout()
        referral_layout.setSpacing(4)
        referral_label = QLabel("Referral Code (Optional)")
        referral_label.setStyleSheet(get_label_style())
        self.referral_code = QLineEdit()
        self.referral_code.setPlaceholderText("Enter referral code if you have one")
        self.referral_code.setStyleSheet(get_input_style())
        self.referral_code.setFixedHeight(DIMENSIONS['input_height'])
        referral_layout.addWidget(referral_label)
        referral_layout.addWidget(self.referral_code)

        # Add all form fields
        form_layout.addLayout(username_layout)
        form_layout.addLayout(password_layout)
        form_layout.addLayout(confirm_password_layout)
        form_layout.addWidget(self.show_password_btn)
        form_layout.addLayout(email_layout)
        form_layout.addLayout(verify_layout)
        form_layout.addLayout(rbpk_username_layout)
        form_layout.addLayout(referral_layout)

        # Status indicator
        self.status_frame = QFrame()
        status_layout = QHBoxLayout(self.status_frame)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(8)

        self.status_icon = QLabel()
        self.status_icon.setFixedSize(16, 16)
        self.status_icon.setStyleSheet("font-weight: bold;")

        self.status_label = QLabel("Email verification required")
        self.status_label.setStyleSheet(get_status_label_style("error"))
        self.status_label.setVisible(True)
        self.status_label.setWordWrap(True)

        status_layout.addWidget(self.status_icon)
        status_layout.addWidget(self.status_label, 1)
        
        # Set initial status
        self.status_icon.setText("❌")
        self.status_icon.setVisible(True)

        # Buttons section
        buttons_layout = QVBoxLayout()
        buttons_layout.setSpacing(10)

        self.register_btn = QPushButton("Create Account")
        self.register_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.register_btn.setStyleSheet(get_secondary_button_style())
        self.register_btn.setFixedHeight(DIMENSIONS['button_height'])

        buttons_layout.addWidget(self.register_btn)

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setFrameShadow(QFrame.Sunken)
        divider.setStyleSheet(get_divider_style())

        # Login link
        self.login_btn = QPushButton("Already have an account? Sign in")
        self.login_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.login_btn.setStyleSheet(get_text_button_style())

        # Add all sections to card layout
        card_layout.addLayout(header_layout)
        card_layout.addSpacing(15)
        card_layout.addLayout(form_layout)
        card_layout.addWidget(self.status_frame)
        card_layout.addSpacing(8)
        card_layout.addLayout(buttons_layout)
        card_layout.addWidget(divider)
        card_layout.addWidget(self.login_btn, 0, Qt.AlignCenter)

        # Add card to content widget
        content_layout.addWidget(self.card, 0, Qt.AlignCenter)
        content_layout.addStretch()

        # Set content widget to scroll area
        scroll_area.setWidget(content_widget)

        # Center the scroll area
        main_layout.addWidget(scroll_area, 0, Qt.AlignCenter)
        self.setLayout(main_layout)

    def connect_signals(self):
        """Connect all UI signals to their handlers."""
        self.get_code_btn.clicked.connect(self._wrap_block_ui(self.send_code))
        self.verify_email_btn.clicked.connect(self._wrap_block_ui(self.verify_code))
        self.register_btn.clicked.connect(self._wrap_block_ui(self.on_register))
        self.show_password_btn.clicked.connect(self.toggle_password_visibility)
        self.login_btn.clicked.connect(self.go_to_login)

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
            if status_type == "clear":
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
        
        if auto_clear and status_type in ["success", "info"]:
            self.status_timer.start(5000)  # Clear after 5 seconds

    def toggle_password_visibility(self):
        """Enhanced password visibility toggle for both password fields."""
        is_visible = self.show_password_btn.isChecked()
        echo_mode = QLineEdit.Normal if is_visible else QLineEdit.Password
        self.app_password.setEchoMode(echo_mode)
        self.confirm_password.setEchoMode(echo_mode)
        self.show_password_btn.setText("👁‍🗨 Hide Passwords" if is_visible else "👁 Show Passwords")

    def send_code(self):
        """Enhanced email verification code sending."""
        if not check_internet():
            self.update_status("❌ No internet connection available", "error")
            return

        email = self.app_email.text().strip()
        
        # Enhanced email validation
        if not email:
            self.update_status("Please enter your email address", "warning")
            self.app_email.setFocus()
            return
            
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            self.update_status("Please enter a valid email address", "error")
            self.app_email.setFocus()
            return

        self.generated_code = str(random.randint(100000, 999999))
        self.update_status("Sending verification code...", "info", auto_clear=False)
        QApplication.processEvents()
        
        if send_email(email, self.generated_code):
            self.update_status("✉️ Verification code sent! Check your email", "success")
            self.get_code_btn.setText("Resend")
        else:
            self.update_status("Failed to send verification code. Try again.", "error")

    def verify_code(self):
        """Enhanced email verification."""
        entered_code = self.verify_code_input.text().strip()
        
        if not self.generated_code:
            self.update_status("Please request verification code first", "warning")
            return
            
        if not entered_code:
            self.update_status("Please enter the verification code", "warning")
            self.verify_code_input.setFocus()
            return
            
        if len(entered_code) != 6 or not entered_code.isdigit():
            self.update_status("Please enter a valid 6-digit code", "warning")
            return

        if entered_code == self.generated_code:
            self.email_verified = True
            self.update_status("✅ Email verified successfully!", "success")
            self.verify_email_btn.setText("Verified")
            self.verify_email_btn.setDisabled(True)
        else:
            self.update_status("Incorrect verification code. Please try again.", "error")

    def on_register(self):
        """Enhanced registration process with comprehensive validation."""
        if not check_internet():
            self.update_status("❌ No internet connection available", "error")
            return

        if not self.email_verified:
            self.update_status("Please verify your email first", "warning")
            return

        # Get all field values
        username = self.app_username.text().strip()
        password = self.app_password.text().strip()
        confirm_pw = self.confirm_password.text().strip()
        email = self.app_email.text().strip()
        rbpk_user = self.rbpk_username.text().strip()
        referral_code = self.referral_code.text().strip()

        # Comprehensive validation
        if not all([username, password, confirm_pw, email, rbpk_user]):
            self.update_status("All required fields must be filled", "error")
            return

        if len(username) < 3:
            self.update_status("Username must be at least 3 characters long", "error")
            return

        if len(password) < 6:
            self.update_status("Password must be at least 6 characters long", "error")
            return

        if password != confirm_pw:
            self.update_status("Passwords do not match", "error")
            return

        self.update_status("Creating account...", "info", auto_clear=False)
        
        try:
            if not self.db:
                self.update_status("Database connection failed", "error")
                return

            # Check if username already exists
            if self.db.collection("users").document(username).get().exists:
                self.update_status("Username already exists. Choose another one.", "error")
                return

            # Generate unique referral code for this user
            user_referral_code = generate_unique_referral_code()
            
            # Ensure referral code is unique
            while True:
                existing_ref = self.db.collection("users").where("user_referral_code", "==", user_referral_code).limit(1).get()
                if not existing_ref:
                    break
                user_referral_code = generate_unique_referral_code()

            # Validate referral code if provided
            referred_by_code = ""
            if referral_code:
                referrer_query = self.db.collection("users").where("user_referral_code", "==", referral_code.upper()).limit(1).get()
                if referrer_query:
                    referred_by_code = referral_code.upper()
                    self.update_status("✅ Valid referral code applied!", "success")
                else:
                    self.update_status("⚠️ Invalid referral code, continuing without referral", "warning")

            # Create user data with enhanced referral tracking
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            user_data = {
                "username_app": username,
                "password_app": hashed_password,
                "email_app": email,
                "rbpk_username": rbpk_user,
                "user_referral_code": user_referral_code,  # User's unique referral code
                "referred_by": referred_by_code,  # Store the referral code (not username)
                "membership": False,  # New users start as free
                "created_at": firestore.SERVER_TIMESTAMP,
                "email_verified": True,
                "premium_referrals": 0,  # Track premium referrals only
                "total_referrals": 0     # Track all referrals
            }

            # Save to database
            self.db.collection("users").document(username).set(user_data)

            # Update referrer's statistics if applicable
            if referred_by_code:
                try:
                    # Find the referrer and update their total referrals
                    referrer_query = self.db.collection("users").where("user_referral_code", "==", referred_by_code).limit(1).get()
                    if referrer_query:
                        referrer_doc = referrer_query[0].reference
                        referrer_doc.update({"total_referrals": firestore.Increment(1)})
                except Exception as e:
                    print(f"Error updating referrer stats: {e}")
                    pass  # Don't fail registration if referrer update fails

            self.update_status("🎉 Account created successfully!", "success")
            
            # Success message with referral code
            success_msg = f"""Account created successfully for {username}!

Your unique referral code: {user_referral_code}

Share this code with friends to earn rewards when they sign up!"""

            if referred_by:
                success_msg += f"\n\nYou were referred by: {referred_by}"

            QMessageBox.information(self, "Success!", success_msg)
            self.clear_fields()
            
        except Exception as e:
            self.update_status(f"Registration failed: {str(e)}", "error")

    def clear_fields(self):
        """Enhanced field clearing."""
        fields = [
            self.app_username, self.app_password, self.confirm_password,
            self.app_email, self.verify_code_input, self.rbpk_username, 
            self.referral_code
        ]
        
        for field in fields:
            field.clear()
            
        self.email_verified = False
        self.generated_code = None
        self.show_password_btn.setChecked(False)
        self.app_password.setEchoMode(QLineEdit.Password)
        self.confirm_password.setEchoMode(QLineEdit.Password)
        self.show_password_btn.setText("👁 Show Passwords")
        self.get_code_btn.setText("Get Code")
        self.verify_email_btn.setText("Verify")
        self.verify_email_btn.setDisabled(False)
        self.update_status("Email verification required", "error", auto_clear=False)
        self.status_icon.setText("❌")
        self.app_username.setFocus()

    def go_to_login(self):
        """Navigate to login page."""
        if self.stack:
            self.stack.setCurrentIndex(0)  # Switch to login page
            # Clear fields when switching
            self.clear_fields()

# Test the register page independently
if __name__ == "__main__":
    if not check_internet():
        print("❌ No internet connection. App will not start.")
        sys.exit(1)

    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    register_page = RegisterPage()
    register_page.setWindowTitle("RBPK - Register")
    register_page.setFixedSize(450, 700)
    register_page.show()
    
    sys.exit(app.exec())