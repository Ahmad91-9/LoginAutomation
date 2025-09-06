"""
Enhanced Main Application UI for RBPK.
Streamlined dashboard for premium users with referral tracking.
"""

import sys
from datetime import datetime
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, 
    QHBoxLayout, QFrame, QScrollArea, QGridLayout, QLineEdit,
    QMessageBox
)
from PySide6.QtGui import QFont, QCursor, QPixmap
from PySide6.QtCore import Qt, QTimer

from styles import (
    COLORS, FONTS, DIMENSIONS, get_primary_button_style, get_secondary_button_style,
    get_text_button_style, get_card_style, get_label_style, get_input_style,
    get_status_label_style
)
from app_constants import LOGIN_IDX, AUTOMATION_IDX, CONTACT_INFO, APP_CONFIG

class MainAppPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.username = None
        self.user_data = None
        self.setup_ui()
        self.connect_signals()

    def setup_ui(self):
        """Setup the streamlined main application UI for premium users only."""
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(0)

        # Scroll area for dashboard content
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
        
        # Automation Bot section
        self.create_automation_section(content_layout)
        
        # Profile section
        self.create_profile_section(content_layout)
        
        # Referral system
        self.create_referral_section(content_layout)

        # Set content to scroll area
        scroll_area.setWidget(content_widget)

        # Center the scroll area
        main_layout.addWidget(scroll_area, 0, Qt.AlignCenter)
        self.setLayout(main_layout)

    def create_header_section(self, parent_layout):
        """Create the header section with user info and logout."""
        header_card = QFrame()
        header_card.setStyleSheet(get_card_style())
        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(25, 20, 25, 20)
        header_layout.setSpacing(15)

        # Welcome message
        self.welcome_label = QLabel("🚀 RBPK Premium Dashboard")
        self.welcome_label.setStyleSheet(f"{FONTS['title']} color: {COLORS['text']};")
        self.welcome_label.setAlignment(Qt.AlignCenter)

        # User info layout
        user_info_layout = QHBoxLayout()
        user_info_layout.setSpacing(15)

        # User details
        user_details_layout = QVBoxLayout()
        user_details_layout.setSpacing(5)
        
        self.user_name_label = QLabel("Welcome back!")
        self.user_name_label.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        
        self.membership_status_label = QLabel("⭐ Premium Member")
        self.membership_status_label.setStyleSheet(get_status_label_style("success"))
        
        user_details_layout.addWidget(self.user_name_label)
        user_details_layout.addWidget(self.membership_status_label)

        # Logout button
        self.logout_btn = QPushButton("🚪 Logout")
        self.logout_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.logout_btn.setStyleSheet(get_text_button_style())
        self.logout_btn.setFixedHeight(40)
        
        user_info_layout.addLayout(user_details_layout, 8)
        user_info_layout.addWidget(self.logout_btn, 2)

        header_layout.addWidget(self.welcome_label)
        header_layout.addLayout(user_info_layout)

        parent_layout.addWidget(header_card)

    def create_automation_section(self, parent_layout):
        """Create automation bot section."""
        automation_card = QFrame()
        automation_card.setStyleSheet(get_card_style())
        automation_layout = QVBoxLayout(automation_card)
        automation_layout.setContentsMargins(25, 20, 25, 20)
        automation_layout.setSpacing(15)

        automation_title = QLabel("🤖 RBPK Automation Bot")
        automation_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        automation_layout.addWidget(automation_title)

        # Description
        desc_text = QLabel("Automate your RBPK tasks with our powerful automation script. Click below to access the automation interface.")
        desc_text.setStyleSheet(f"{FONTS['body']} color: {COLORS['text_light']};")
        desc_text.setWordWrap(True)
        automation_layout.addWidget(desc_text)

        # Run button
        self.run_bot_btn = QPushButton("🚀 Run Automation")
        self.run_bot_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.run_bot_btn.setStyleSheet(get_primary_button_style())
        self.run_bot_btn.setFixedHeight(50)
        automation_layout.addWidget(self.run_bot_btn)

        parent_layout.addWidget(automation_card)

    def create_profile_section(self, parent_layout):
        """Create user profile section."""
        profile_card = QFrame()
        profile_card.setStyleSheet(get_card_style())
        profile_layout = QVBoxLayout(profile_card)
        profile_layout.setContentsMargins(25, 20, 25, 20)
        profile_layout.setSpacing(15)

        profile_title = QLabel("👤 Profile Information")
        profile_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        profile_layout.addWidget(profile_title)

        # Profile info grid
        self.profile_info_layout = QVBoxLayout()
        self.profile_info_layout.setSpacing(8)
        
        # Will be populated when user data is set
        profile_layout.addLayout(self.profile_info_layout)

        # View Profile button
        self.view_profile_btn = QPushButton("👁 View Full Profile")
        self.view_profile_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.view_profile_btn.setStyleSheet(get_secondary_button_style())
        self.view_profile_btn.setFixedHeight(40)
        profile_layout.addWidget(self.view_profile_btn)

        parent_layout.addWidget(profile_card)

    def create_referral_section(self, parent_layout):
        """Create referral tracking section."""
        referral_card = QFrame()
        referral_card.setStyleSheet(get_card_style())
        referral_layout = QVBoxLayout(referral_card)
        referral_layout.setContentsMargins(25, 20, 25, 20)
        referral_layout.setSpacing(15)

        referral_title = QLabel("👥 Referral System")
        referral_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        referral_layout.addWidget(referral_title)

        # Referral code display
        code_layout = QHBoxLayout()
        code_layout.setSpacing(10)
        
        self.referral_code_label = QLabel("Your Code: Loading...")
        self.referral_code_label.setStyleSheet(f"{FONTS['body']} color: {COLORS['text']};")
        
        code_layout.addWidget(self.referral_code_label, 7)
        
        # Action buttons
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(8)
        
        self.copy_code_btn = QPushButton("📋 Copy")
        self.copy_code_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.copy_code_btn.setStyleSheet(get_secondary_button_style())
        self.copy_code_btn.setFixedHeight(35)
        
        self.share_code_btn = QPushButton("📤 Share")
        self.share_code_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.share_code_btn.setStyleSheet(get_secondary_button_style())
        self.share_code_btn.setFixedHeight(35)
        
        buttons_layout.addWidget(self.copy_code_btn)
        buttons_layout.addWidget(self.share_code_btn)
        
        referral_layout.addLayout(code_layout)
        referral_layout.addLayout(buttons_layout)

        parent_layout.addWidget(referral_card)

    def connect_signals(self):
        """Connect UI signals to their handlers."""
        self.logout_btn.clicked.connect(self.logout)
        self.run_bot_btn.clicked.connect(self.run_automation_bot)
        self.view_profile_btn.clicked.connect(self.show_profile)
        self.copy_code_btn.clicked.connect(self.copy_referral_code)
        self.share_code_btn.clicked.connect(self.share_referral_code)

    def set_current_user(self, username, user_data):
        """Set current user and update dashboard with their data."""
        # Check if user has premium membership
        if not user_data.get("membership", False):
            QMessageBox.critical(
                self, 
                "❌ Access Denied", 
                "This feature is only available for premium members.\nPlease upgrade your membership to access the main application."
            )
            self.logout()
            return
            
        self.username = username
        self.user_data = user_data
        
        # Update header
        self.user_name_label.setText(f"Welcome back, {username}!")
        
        # Update profile section
        self.update_profile_info()
        
        # Update referral code
        referral_code = user_data.get("user_referral_code", "Not Available")
        self.referral_code_label.setText(f"Your Code: {referral_code}")

    def update_profile_info(self):
        """Update the profile information display."""
        if not self.user_data:
            return
            
        # Clear existing profile info
        for i in reversed(range(self.profile_info_layout.count())): 
            self.profile_info_layout.itemAt(i).widget().setParent(None)
        
        # Add profile items
        profile_items = [
            ("Username", self.username),
            ("Email", self.user_data.get('email_app', 'N/A')),
            ("RBPK Username", self.user_data.get('rbpk_username', 'N/A')),
            ("Referrals Made", str(self.user_data.get('referral_count', 0)))
        ]
        
        for label, value in profile_items:
            item_layout = QHBoxLayout()
            item_layout.setSpacing(10)
            
            label_widget = QLabel(f"{label}:")
            label_widget.setStyleSheet(f"{FONTS['small']} color: {COLORS['text_light']};")
            label_widget.setFixedWidth(100)
            
            value_widget = QLabel(value)
            value_widget.setStyleSheet(f"{FONTS['small']} color: {COLORS['text']};")
            
            item_layout.addWidget(label_widget)
            item_layout.addWidget(value_widget)
            item_layout.addStretch()
            
            self.profile_info_layout.addLayout(item_layout)

    def run_automation_bot(self):
        """Navigate to the automation page."""
        if not self.user_data:
            QMessageBox.warning(self, "⚠️ Login Required", "Please log in first to access automation features.")
            return
            
        if self.stack:
            # Get the automation page and set user data
            automation_page = self.stack.widget(AUTOMATION_IDX)
            if hasattr(automation_page, 'set_current_user'):
                automation_page.set_current_user(self.username, self.user_data)
            
            # Navigate to automation page
            self.stack.setCurrentIndex(AUTOMATION_IDX)

    def show_profile(self):
        """Show detailed user profile information."""
        if not self.user_data:
            return
            
        profile_info = f"""
👤 User Profile Information:

Username: {self.username}
Email: {self.user_data.get('email_app', 'N/A')}
RBPK Username: {self.user_data.get('rbpk_username', 'N/A')}
Referral Code: {self.user_data.get('user_referral_code', 'N/A')}
Referrals Made: {self.user_data.get('referral_count', 0)}
Membership: ✅ Premium

Referred By: {self.user_data.get('referred_by', 'Direct signup')}
        """
        
        QMessageBox.information(self, "👤 Profile Information", profile_info)

    def copy_referral_code(self):
        """Copy referral code to clipboard."""
        referral_code = self.user_data.get("user_referral_code") if self.user_data else None
        if referral_code:
            clipboard = QApplication.clipboard()
            clipboard.setText(referral_code)
            QMessageBox.information(self, "📋 Copied", f"Referral code '{referral_code}' copied to clipboard!")
        else:
            QMessageBox.warning(self, "❌ Error", "No referral code available")

    def share_referral_code(self):
        """Share referral code."""
        referral_code = self.user_data.get("user_referral_code") if self.user_data else None
        if referral_code:
            share_message = f"""
🎯 Join RBPK with my referral code!

Use code: {referral_code}

Get started at: {CONTACT_INFO.get('website', 'https://rbpk.com')}

Benefits:
• Exclusive access to RBPK tools
• Premium features and analytics
• Join a growing community of users
            """
            QMessageBox.information(self, "📤 Share Referral Code", share_message)
        else:
            QMessageBox.warning(self, "❌ Error", "No referral code available")

    def logout(self):
        """Log out and return to login page."""
        if self.stack:
            self.stack.setCurrentIndex(LOGIN_IDX)

# Test the main app page independently
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    main_app = MainAppPage()
    main_app.setWindowTitle("RBPK - Main Application")
    main_app.setFixedSize(450, 700)
    main_app.show()
    
    sys.exit(app.exec())