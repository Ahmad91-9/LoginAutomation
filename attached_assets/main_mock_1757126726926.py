"""
TEMPORARY Mock Main Application - Test UI without Firebase database
Use this to test the 4-page navigation system while you get fresh Firebase credentials.
"""

from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from mock_login_ui import MockLoginPage
from register_ui import RegisterPage
from main_app_ui import MainAppPage
from membership_ui import MembershipPage
from styles import get_main_window_style
from app_constants import LOGIN_IDX, REGISTER_IDX, MAIN_APP_IDX, MEMBERSHIP_IDX, APP_CONFIG

class MockMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Enhanced window configuration
        window_size = APP_CONFIG['window_size']
        self.setWindowTitle(f"{APP_CONFIG['app_name']} v{APP_CONFIG['version']} - MOCK MODE")
        self.setFixedSize(window_size[0], window_size[1])  # Fixed size - non-resizable
        self.setWindowFlags(Qt.Window | Qt.WindowCloseButtonHint | Qt.WindowMinimizeButtonHint)
        
        # Apply main window styling
        self.setStyleSheet(get_main_window_style())

        # Create stacked widget for comprehensive page navigation
        self.stacked_widget = QStackedWidget(self)
        self.setCentralWidget(self.stacked_widget)

        # Initialize all pages with stack reference
        self.login_page = MockLoginPage(self.stacked_widget)
        self.register_page = RegisterPage(self.stacked_widget)
        self.main_app_page = MainAppPage(self.stacked_widget)
        self.membership_page = MembershipPage(self.stacked_widget)

        # Add pages to stack in the order defined by constants
        self.stacked_widget.addWidget(self.login_page)      # LOGIN_IDX = 0
        self.stacked_widget.addWidget(self.register_page)   # REGISTER_IDX = 1
        self.stacked_widget.addWidget(self.main_app_page)   # MAIN_APP_IDX = 2
        self.stacked_widget.addWidget(self.membership_page) # MEMBERSHIP_IDX = 3

        # Start with login page
        self.stacked_widget.setCurrentIndex(LOGIN_IDX)
        
        # Center window on screen
        self.center_window()

    def center_window(self):
        """Center the window on the screen."""
        screen = QApplication.primaryScreen().geometry()
        window = self.geometry()
        self.move(
            (screen.width() - window.width()) // 2,
            (screen.height() - window.height()) // 2
        )


if __name__ == "__main__":
    app = QApplication([])
    app.setStyle("Fusion")

    # Set application icon if available
    try:
        app.setWindowIcon(QIcon("icon.ico"))
    except:
        pass

    window = MockMainWindow()
    window.show()
    app.exec()