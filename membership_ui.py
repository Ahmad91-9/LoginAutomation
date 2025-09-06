"""
Enhanced Membership UI for RBPK Application.
Professional membership upgrade page with subscription plans and payment options.
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, 
    QHBoxLayout, QFrame, QScrollArea, QGridLayout, QSpacerItem, 
    QSizePolicy, QMessageBox
)
from PySide6.QtGui import QFont, QCursor, QPixmap
from PySide6.QtCore import Qt, QTimer

from styles import (
    COLORS, FONTS, DIMENSIONS, get_primary_button_style, get_secondary_button_style,
    get_text_button_style, get_card_style, get_label_style, get_divider_style,
    get_status_label_style
)
from app_constants import LOGIN_IDX, MAIN_APP_IDX, MEMBERSHIP_PLANS, CONTACT_INFO

class MembershipPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.username = None
        self.user_data = None
        self.setup_ui()
        self.connect_signals()
        
        # Auto-clear status after 5 seconds
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(lambda: self.update_status(""))

    def setup_ui(self):
        """Setup the comprehensive membership UI."""
        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(0)

        # Scroll area for the content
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
        header_card = QFrame()
        header_card.setStyleSheet(get_card_style())
        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(25, 20, 25, 20)
        header_layout.setSpacing(10)

        # Welcome message
        self.welcome_label = QLabel("Unlock Premium Features")
        self.welcome_label.setStyleSheet(f"{FONTS['title']} color: {COLORS['text']};")
        self.welcome_label.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Choose the perfect plan to supercharge your RBPK experience")
        subtitle.setStyleSheet(f"{FONTS['body']} color: {COLORS['text_light']};")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setWordWrap(True)

        header_layout.addWidget(self.welcome_label)
        header_layout.addWidget(subtitle)

        # Current status section
        status_frame = QFrame()
        status_layout = QHBoxLayout(status_frame)
        status_layout.setContentsMargins(0, 5, 0, 5)
        status_layout.setSpacing(8)

        status_icon = QLabel("🔒")
        status_icon.setStyleSheet("font-size: 16px;")
        self.status_label = QLabel("Free Account - Limited Access")
        self.status_label.setStyleSheet(get_status_label_style("warning"))

        status_layout.addWidget(status_icon)
        status_layout.addWidget(self.status_label, 1)
        
        header_layout.addWidget(status_frame)

        # Plans section
        plans_card = QFrame()
        plans_card.setStyleSheet(get_card_style())
        plans_layout = QVBoxLayout(plans_card)
        plans_layout.setContentsMargins(20, 20, 20, 20)
        plans_layout.setSpacing(15)

        plans_title = QLabel("Choose Your Plan")
        plans_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        plans_title.setAlignment(Qt.AlignCenter)
        plans_layout.addWidget(plans_title)

        # Create plan cards
        self.create_plan_cards(plans_layout)

        # Benefits section
        benefits_card = QFrame()
        benefits_card.setStyleSheet(get_card_style())
        benefits_layout = QVBoxLayout(benefits_card)
        benefits_layout.setContentsMargins(25, 20, 25, 20)
        benefits_layout.setSpacing(15)

        benefits_title = QLabel("🌟 Why Upgrade?")
        benefits_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        benefits_layout.addWidget(benefits_title)

        benefits = [
            "🚀 Unlock all premium RBPK tools and features",
            "📊 Advanced analytics and detailed reporting",
            "👥 Unlimited referral tracking and management", 
            "🎨 Customize your dashboard with premium themes",
            "⚡ Priority support and faster response times",
            "🔄 Early access to new features and updates",
            "📱 Mobile app access (coming soon)",
            "🔐 Enhanced security and backup features"
        ]

        for benefit in benefits:
            benefit_label = QLabel(benefit)
            benefit_label.setStyleSheet(f"{FONTS['body']} color: {COLORS['text']}; padding: 5px 0px;")
            benefit_label.setWordWrap(True)
            benefits_layout.addWidget(benefit_label)

        # Support section
        support_card = QFrame()
        support_card.setStyleSheet(get_card_style())
        support_layout = QVBoxLayout(support_card)
        support_layout.setContentsMargins(25, 20, 25, 20)
        support_layout.setSpacing(12)

        support_title = QLabel("💬 Need Help?")
        support_title.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
        support_layout.addWidget(support_title)

        support_text = QLabel(f"Contact our support team:\n📞 {CONTACT_INFO['support_phone']}\n📧 {CONTACT_INFO['support_email']}")
        support_text.setStyleSheet(f"{FONTS['body']} color: {COLORS['text_light']};")
        support_text.setWordWrap(True)
        support_layout.addWidget(support_text)

        # Action buttons
        actions_layout = QVBoxLayout()
        actions_layout.setSpacing(10)

        self.continue_free_btn = QPushButton("Continue with Free Account")
        self.continue_free_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.continue_free_btn.setStyleSheet(get_text_button_style())
        self.continue_free_btn.setFixedHeight(35)

        self.logout_btn = QPushButton("🚪 Log Out")
        self.logout_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.logout_btn.setStyleSheet(get_text_button_style())
        self.logout_btn.setFixedHeight(35)

        actions_layout.addWidget(self.continue_free_btn, 0, Qt.AlignCenter)
        actions_layout.addWidget(self.logout_btn, 0, Qt.AlignCenter)

        # Status indicator for actions
        self.action_status_frame = QFrame()
        action_status_layout = QHBoxLayout(self.action_status_frame)
        action_status_layout.setContentsMargins(0, 0, 0, 0)
        action_status_layout.setSpacing(8)

        self.action_status_icon = QLabel()
        self.action_status_icon.setFixedSize(16, 16)
        self.action_status_label = QLabel("")
        self.action_status_label.setStyleSheet(get_status_label_style("info"))
        self.action_status_label.setVisible(False)
        self.action_status_label.setWordWrap(True)

        action_status_layout.addWidget(self.action_status_icon)
        action_status_layout.addWidget(self.action_status_label, 1)

        # Add all sections to content
        content_layout.addWidget(header_card)
        content_layout.addWidget(plans_card)
        content_layout.addWidget(benefits_card)
        content_layout.addWidget(support_card)
        content_layout.addWidget(self.action_status_frame)
        content_layout.addLayout(actions_layout)
        content_layout.addStretch()

        # Set content to scroll area
        scroll_area.setWidget(content_widget)

        # Center the scroll area
        main_layout.addWidget(scroll_area, 0, Qt.AlignCenter)
        self.setLayout(main_layout)

    def create_plan_cards(self, parent_layout):
        """Create individual plan cards for each membership tier."""
        for plan_key, plan_data in MEMBERSHIP_PLANS.items():
            plan_frame = QFrame()
            plan_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['background']};
                    border: 2px solid {COLORS['border']};
                    border-radius: 10px;
                    padding: 0px;
                    margin: 5px;
                }}
                QFrame:hover {{
                    border: 2px solid {COLORS['primary']};
                }}
            """)
            
            plan_layout = QVBoxLayout(plan_frame)
            plan_layout.setContentsMargins(15, 15, 15, 15)
            plan_layout.setSpacing(10)

            # Plan header
            plan_name = QLabel(plan_data["name"])
            plan_name.setStyleSheet(f"{FONTS['subtitle']} color: {COLORS['text']};")
            plan_name.setAlignment(Qt.AlignCenter)

            # Price
            price_text = f"${plan_data['price']:.2f}/{plan_data['duration']}"
            plan_price = QLabel(price_text)
            plan_price.setStyleSheet(f"{FONTS['title']} color: {COLORS['primary']};")
            plan_price.setAlignment(Qt.AlignCenter)

            # Features
            features_layout = QVBoxLayout()
            features_layout.setSpacing(5)
            
            for feature in plan_data["features"]:
                feature_label = QLabel(f"✓ {feature}")
                feature_label.setStyleSheet(f"{FONTS['small']} color: {COLORS['text']};")
                feature_label.setWordWrap(True)
                features_layout.addWidget(feature_label)

            # Upgrade button
            upgrade_btn = QPushButton(f"Choose {plan_data['name']}")
            upgrade_btn.setCursor(QCursor(Qt.PointingHandCursor))
            
            if plan_key == "basic":
                upgrade_btn.setStyleSheet(get_secondary_button_style())
            elif plan_key == "premium":
                upgrade_btn.setStyleSheet(get_primary_button_style())
            else:  # enterprise
                upgrade_btn.setStyleSheet(f"""
                    QPushButton {{
                        background: linear-gradient(45deg, {COLORS['primary']}, {COLORS['secondary']});
                        color: white;
                        border: none;
                        border-radius: 8px;
                        padding: 14px 20px;
                        font-weight: 600;
                        font-size: 14px;
                        font-family: 'Segoe UI', Arial;
                    }}
                    QPushButton:hover {{
                        background: linear-gradient(45deg, {COLORS['primary_dark']}, {COLORS['secondary_dark']});
                    }}
                """)
            
            upgrade_btn.setFixedHeight(40)
            upgrade_btn.clicked.connect(lambda checked, p=plan_key: self.upgrade_membership(p))

            # Add to plan layout
            plan_layout.addWidget(plan_name)
            plan_layout.addWidget(plan_price)
            plan_layout.addSpacing(5)
            plan_layout.addLayout(features_layout)
            plan_layout.addSpacing(5)
            plan_layout.addWidget(upgrade_btn)

            parent_layout.addWidget(plan_frame)

    def connect_signals(self):
        """Connect all UI signals to their handlers."""
        self.continue_free_btn.clicked.connect(self.continue_with_free)
        self.logout_btn.clicked.connect(self.logout)

    def set_current_user(self, username, user_data):
        """Set the current user data and update UI accordingly."""
        self.username = username
        self.user_data = user_data
        
        # Update welcome message
        self.welcome_label.setText(f"Welcome, {username}!")
        
        # Update status based on membership
        membership_status = user_data.get("membership", False)
        if membership_status:
            self.status_label.setText("✅ Premium Member - Full Access")
            self.status_label.setStyleSheet(get_status_label_style("success"))
        else:
            self.status_label.setText("🔒 Free Account - Limited Access")
            self.status_label.setStyleSheet(get_status_label_style("warning"))

    def upgrade_membership(self, plan_name):
        """Handle membership upgrade process."""
        plan_data = MEMBERSHIP_PLANS.get(plan_name)
        if not plan_data:
            return

        self.update_status(f"Initiating {plan_data['name']} upgrade...", "info")
        
        # Show payment information dialog
        payment_dialog = QMessageBox(self)
        payment_dialog.setWindowTitle("Payment Information")
        payment_dialog.setIcon(QMessageBox.Information)
        
        message = f"""
        {plan_data['name']} - ${plan_data['price']:.2f}/{plan_data['duration']}

        To complete your upgrade:
        
        1. Contact our sales team at {CONTACT_INFO['support_phone']}
        2. Or email us at {CONTACT_INFO['support_email']}
        3. Reference your username: {self.username or 'Not logged in'}
        
        We'll process your payment and activate your membership within 24 hours.
        
        Features included:
        """
        
        for feature in plan_data['features']:
            message += f"\n• {feature}"
            
        payment_dialog.setText(message)
        payment_dialog.setStandardButtons(QMessageBox.Ok)
        payment_dialog.exec()
        
        self.update_status(f"Contact support to complete {plan_data['name']} upgrade", "success")

    def continue_with_free(self):
        """Continue with free account to main app."""
        if self.stack and self.username:
            self.update_status("Accessing RBPK with free account...", "info")
            QTimer.singleShot(1000, lambda: self.stack.setCurrentIndex(MAIN_APP_IDX))
        else:
            self.update_status("Please log in first", "error")

    def logout(self):
        """Log out and return to login page."""
        if self.stack:
            self.update_status("Logging out...", "info")
            QTimer.singleShot(1000, lambda: self.stack.setCurrentIndex(LOGIN_IDX))

    def update_status(self, message, status_type="info", auto_clear=True):
        """Update status message with auto-clear functionality."""
        if not message:
            self.action_status_label.setVisible(False)
            self.action_status_icon.setVisible(False)
            self.status_timer.stop()
            return
            
        self.action_status_label.setText(message)
        self.action_status_label.setStyleSheet(get_status_label_style(status_type))
        self.action_status_label.setVisible(True)
        
        # Icon mapping
        icon_map = {
            "success": "✅", 
            "error": "❌", 
            "warning": "⚠️", 
            "info": "ℹ️"
        }
        self.action_status_icon.setText(icon_map.get(status_type, "ℹ️"))
        self.action_status_icon.setVisible(True)
        
        if auto_clear:
            self.status_timer.start(5000)

# Test the membership page independently
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    membership_page = MembershipPage()
    membership_page.setWindowTitle("RBPK - Membership")
    membership_page.setFixedSize(450, 700)
    membership_page.show()
    
    sys.exit(app.exec())