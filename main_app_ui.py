"""
Enhanced Main Application UI for RBPK.
Streamlined dashboard for premium users with enhanced referral tracking.
Only counts premium referrals and shows complete referral information.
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

import firebase_admin
from firebase_admin import credentials, firestore

from styles import (
    COLORS, FONTS, DIMENSIONS, get_primary_button_style, get_secondary_button_style,
    get_text_button_style, get_card_style, get_label_style, get_input_style,
    get_status_label_style
)
from app_constants import LOGIN_IDX, AUTOMATION_IDX, CONTACT_INFO, APP_CONFIG

# Firebase initialization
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

class MainAppPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.username = None
        self.user_data = None
        self.db = initialize_firebase()
        self.referral_data = {}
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
        
        # Enhanced Referral system with complete information
        self.create_enhanced_referral_section(content_layout)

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

    def create_enhanced_referral_section(self, parent_layout):
        """Create enhanced referral tracking section with complete information."""
        referral_card = QFrame()
        referral_card.setStyleSheet(get_card_style())
        referral_layout = QVBoxLayout(referral_card)
        referral_layout.setContentsMargins(25, 20, 25, 20)
        referral_layout.setSpacing(15)

        referral_title = QLabel("👥 Enhanced Referral System")
        referral_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        referral_layout.addWidget(referral_title)

        # Referral statistics
        stats_layout = QVBoxLayout()
        stats_layout.setSpacing(8)
        
        self.premium_referrals_label = QLabel("Premium Referrals: Loading...")
        self.premium_referrals_label.setStyleSheet(f"{FONTS['body']} color: {COLORS['secondary']}; font-weight: bold;")
        
        self.total_referrals_label = QLabel("Total Referrals: Loading...")
        self.total_referrals_label.setStyleSheet(f"{FONTS['body']} color: {COLORS['text']};")
        
        self.referred_by_label = QLabel("Referred By: Loading...")
        self.referred_by_label.setStyleSheet(f"{FONTS['body']} color: {COLORS['text']};")
        
        stats_layout.addWidget(self.premium_referrals_label)
        stats_layout.addWidget(self.total_referrals_label)
        stats_layout.addWidget(self.referred_by_label)
        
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
        
        self.refresh_referrals_btn = QPushButton("🔄 Refresh")
        self.refresh_referrals_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.refresh_referrals_btn.setStyleSheet(get_primary_button_style())
        self.refresh_referrals_btn.setFixedHeight(35)
        
        buttons_layout.addWidget(self.copy_code_btn)
        buttons_layout.addWidget(self.share_code_btn)
        buttons_layout.addWidget(self.refresh_referrals_btn)
        
        # Detailed referral information
        self.referral_details_label = QLabel("📊 Your Referrals (Premium Only):")
        self.referral_details_label.setStyleSheet(f"{FONTS['body']} color: {COLORS['text']}; font-weight: bold;")
        
        # Scrollable list of referred users
        self.referral_list_widget = QWidget()
        self.referral_list_layout = QVBoxLayout(self.referral_list_widget)
        self.referral_list_layout.setSpacing(5)
        
        referral_layout.addLayout(stats_layout)
        referral_layout.addLayout(code_layout)
        referral_layout.addLayout(buttons_layout)
        referral_layout.addWidget(self.referral_details_label)
        referral_layout.addWidget(self.referral_list_widget)

        parent_layout.addWidget(referral_card)

    def connect_signals(self):
        """Connect UI signals to their handlers."""
        self.logout_btn.clicked.connect(self.logout)
        self.run_bot_btn.clicked.connect(self.run_automation_bot)
        self.view_profile_btn.clicked.connect(self.show_profile)
        self.copy_code_btn.clicked.connect(self.copy_referral_code)
        self.share_code_btn.clicked.connect(self.share_referral_code)
        self.refresh_referrals_btn.clicked.connect(self.refresh_referral_data)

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
        
        # Load and display enhanced referral information
        self.load_referral_data()

    def load_referral_data(self):
        """Load comprehensive referral data from Firebase."""
        if not self.db or not self.username:
            return
            
        try:
            # Get all users to analyze referral network
            users_ref = self.db.collection("users")
            all_users = users_ref.get()
            
            # Initialize counters
            premium_referrals = 0
            total_referrals = 0
            referred_users = []
            user_referral_code = self.user_data.get("user_referral_code", "")
            referred_by = self.user_data.get("referred_by", "Direct signup")
            
            # Analyze each user to find referrals
            for user_doc in all_users:
                user_doc_data = user_doc.to_dict()
                user_referred_by = user_doc_data.get("referred_by", "")
                
                # Check if this user was referred by current user
                if user_referred_by == user_referral_code:
                    total_referrals += 1
                    user_membership = user_doc_data.get("membership", False)
                    
                    # Count premium referrals only
                    if user_membership:
                        premium_referrals += 1
                    
                    # Store user info for display
                    referred_users.append({
                        "username": user_doc.id,
                        "email": user_doc_data.get("email_app", "N/A"),
                        "membership": user_membership,
                        "join_date": user_doc_data.get("created_at", "Unknown")
                    })
            
            # Update UI with referral information
            self.premium_referrals_label.setText(f"Premium Referrals: {premium_referrals} 💎")
            self.total_referrals_label.setText(f"Total Referrals: {total_referrals}")
            self.referred_by_label.setText(f"Referred By: {referred_by if referred_by else 'Direct signup'}")
            
            # Update detailed referral list
            self.update_referral_list(referred_users)
            
            # Store data for later use
            self.referral_data = {
                "premium_count": premium_referrals,
                "total_count": total_referrals,
                "referred_by": referred_by,
                "referred_users": referred_users
            }
            
        except Exception as e:
            print(f"Error loading referral data: {e}")
            self.premium_referrals_label.setText("Premium Referrals: Error loading")
            self.total_referrals_label.setText("Total Referrals: Error loading")

    def update_referral_list(self, referred_users):
        """Update the detailed referral list display."""
        # Clear existing items
        for i in reversed(range(self.referral_list_layout.count())): 
            child = self.referral_list_layout.itemAt(i).widget()
            if child:
                child.setParent(None)
        
        if not referred_users:
            no_referrals_label = QLabel("No referrals yet. Share your code to start earning!")
            no_referrals_label.setStyleSheet(f"{FONTS['small']} color: {COLORS['text_light']};")
            no_referrals_label.setAlignment(Qt.AlignCenter)
            self.referral_list_layout.addWidget(no_referrals_label)
            return
        
        # Add header
        header_label = QLabel(f"Your {len(referred_users)} Referrals:")
        header_label.setStyleSheet(f"{FONTS['small']} color: {COLORS['text']}; font-weight: bold;")
        self.referral_list_layout.addWidget(header_label)
        
        # Add each referred user
        for i, user in enumerate(referred_users[:10]):  # Limit to 10 for UI space
            user_frame = QFrame()
            user_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['background']};
                    border: 1px solid {COLORS['border']};
                    border-radius: 6px;
                    padding: 8px;
                    margin: 2px;
                }}
            """)
            
            user_layout = QHBoxLayout(user_frame)
            user_layout.setContentsMargins(8, 6, 8, 6)
            user_layout.setSpacing(8)
            
            # User info
            user_info = QVBoxLayout()
            user_info.setSpacing(2)
            
            username_label = QLabel(f"👤 {user['username']}")
            username_label.setStyleSheet(f"{FONTS['small']} color: {COLORS['text']}; font-weight: bold;")
            
            membership_status = "💎 Premium" if user['membership'] else "🔓 Free"
            status_color = COLORS['secondary'] if user['membership'] else COLORS['text_light']
            status_label = QLabel(membership_status)
            status_label.setStyleSheet(f"{FONTS['small']} color: {status_color};")
            
            user_info.addWidget(username_label)
            user_info.addWidget(status_label)
            
            user_layout.addLayout(user_info, 1)
            
            self.referral_list_layout.addWidget(user_frame)
        
        # Show "and more" if there are more than 10
        if len(referred_users) > 10:
            more_label = QLabel(f"... and {len(referred_users) - 10} more")
            more_label.setStyleSheet(f"{FONTS['small']} color: {COLORS['text_light']};")
            more_label.setAlignment(Qt.AlignCenter)
            self.referral_list_layout.addWidget(more_label)

    def refresh_referral_data(self):
        """Refresh referral data from database."""
        self.premium_referrals_label.setText("Premium Referrals: Refreshing...")
        self.total_referrals_label.setText("Total Referrals: Refreshing...")
        self.load_referral_data()

    def update_profile_info(self):
        """Update the profile information display."""
        if not self.user_data:
            return
            
        # Clear existing profile info
        for i in reversed(range(self.profile_info_layout.count())): 
            self.profile_info_layout.itemAt(i).widget().setParent(None)
        
        # Add profile items with referral info
        profile_items = [
            ("Username", self.username),
            ("Email", self.user_data.get('email_app', 'N/A')),
            ("RBPK Username", self.user_data.get('rbpk_username', 'N/A')),
            ("Premium Referrals", str(self.referral_data.get('premium_count', 'Loading...')))
        ]
        
        for label, value in profile_items:
            item_layout = QHBoxLayout()
            item_layout.setSpacing(10)
            
            label_widget = QLabel(f"{label}:")
            label_widget.setStyleSheet(f"{FONTS['small']} color: {COLORS['text_light']};")
            label_widget.setFixedWidth(120)
            
            value_widget = QLabel(str(value))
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
        """Show detailed user profile information including complete referral data."""
        if not self.user_data:
            return
        
        referral_info = self.referral_data
        referred_users_list = "\n".join([
            f"• {user['username']} ({'Premium' if user['membership'] else 'Free'})" 
            for user in referral_info.get('referred_users', [])[:10]
        ])
        
        if not referred_users_list:
            referred_users_list = "• No referrals yet"
            
        profile_info = f"""
👤 Complete User Profile:

Username: {self.username}
Email: {self.user_data.get('email_app', 'N/A')}
RBPK Username: {self.user_data.get('rbpk_username', 'N/A')}
Referral Code: {self.user_data.get('user_referral_code', 'N/A')}

💎 Premium Referrals: {referral_info.get('premium_count', 0)}
📊 Total Referrals: {referral_info.get('total_count', 0)}
👥 Referred By: {referral_info.get('referred_by', 'Direct signup')}

Membership: ✅ Premium

Your Referrals:
{referred_users_list}
{"... and more" if len(referral_info.get('referred_users', [])) > 10 else ""}
        """
        
        QMessageBox.information(self, "👤 Complete Profile", profile_info)

    def copy_referral_code(self):
        """Copy referral code to clipboard."""
        referral_code = ""
        if self.user_data:
            referral_code = self.user_data.get("user_referral_code", "")
        
        if referral_code:
            clipboard = QApplication.clipboard()
            clipboard.setText(referral_code)
            QMessageBox.information(self, "📋 Copied!", f"Referral code '{referral_code}' copied to clipboard!")
        else:
            QMessageBox.warning(self, "⚠️ No Code", "No referral code available to copy.")

    def share_referral_code(self):
        """Show referral code sharing options."""
        referral_code = ""
        if self.user_data:
            referral_code = self.user_data.get("user_referral_code", "")
        
        if not referral_code:
            QMessageBox.warning(self, "⚠️ No Code", "No referral code available to share.")
            return
            
        share_message = f"""
📤 Share Your RBPK Referral Code:

Code: {referral_code}

Message to share:
"Join RBPK using my referral code '{referral_code}' and get premium access to powerful automation tools!"

💰 Earn rewards for every premium referral!
        """
        
        QMessageBox.information(self, "📤 Share Referral Code", share_message)

    def logout(self):
        """Handle user logout."""
        reply = QMessageBox.question(
            self, 
            "🚪 Logout Confirmation", 
            "Are you sure you want to logout?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.username = None
            self.user_data = None
            self.referral_data = {}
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