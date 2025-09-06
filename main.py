from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from login_ui import LoginPage
from register_ui import RegisterPage
from main_app_ui import MainAppPage
from membership_ui import MembershipPage
from automation_ui import AutomationPage
from automation_main_ui import AutomationMainPage
from styles import get_main_window_style
from app_constants import LOGIN_IDX, REGISTER_IDX, MAIN_APP_IDX, MEMBERSHIP_IDX, AUTOMATION_IDX, AUTOMATION_MAIN_IDX, APP_CONFIG

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Enhanced window configuration
        window_size = APP_CONFIG['window_size']
        self.setWindowTitle(f"{APP_CONFIG['app_name']} v{APP_CONFIG['version']}")
        self.resize(window_size[0], window_size[1])  # Initial size - now resizable
        self.setWindowFlags(Qt.Window | Qt.WindowCloseButtonHint | Qt.WindowMinimizeButtonHint | Qt.WindowMaximizeButtonHint)
        
        # Apply main window styling
        self.setStyleSheet(get_main_window_style())

        # Create stacked widget for comprehensive page navigation
        self.stacked_widget = QStackedWidget(self)
        self.setCentralWidget(self.stacked_widget)

        # Initialize all pages with stack reference
        self.login_page = LoginPage(self.stacked_widget)
        self.register_page = RegisterPage(self.stacked_widget)
        self.main_app_page = MainAppPage(self.stacked_widget)
        self.membership_page = MembershipPage(self.stacked_widget)
        self.automation_page = AutomationPage(self.stacked_widget)
        self.automation_main_page = AutomationMainPage(self.stacked_widget)

        # Add pages to stack in the order defined by constants
        self.stacked_widget.addWidget(self.login_page)      # LOGIN_IDX = 0
        self.stacked_widget.addWidget(self.register_page)   # REGISTER_IDX = 1
        self.stacked_widget.addWidget(self.main_app_page)   # MAIN_APP_IDX = 2
        self.stacked_widget.addWidget(self.membership_page) # MEMBERSHIP_IDX = 3
        self.stacked_widget.addWidget(self.automation_page) # AUTOMATION_IDX = 4
        self.stacked_widget.addWidget(self.automation_main_page) # AUTOMATION_MAIN_IDX = 5

        # Connect navigation signals between pages
        self.setup_navigation()

        # Start with login page
        self.stacked_widget.setCurrentIndex(LOGIN_IDX)
        
        # Center window on screen
        self.center_window()

    def setup_navigation(self):
        """Setup navigation connections between pages."""
        # Login page navigation is handled internally
        # Register page should redirect to login after successful registration
        # Main app and membership pages handle their own logout/navigation
        pass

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
    
    window = MainWindow()
    window.show()
    app.exec()