"""
Automation Main Runner UI for RBPK.
Runs the downloaded GitHub script in a dedicated page with a read-only
username field auto-filled from the logged-in user's RBPK username.
"""

import os
import sys
import subprocess
import importlib.util
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QFrame,
    QScrollArea, QLineEdit, QProgressBar, QMessageBox, QTextEdit
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import QSizePolicy

from styles import (
    COLORS, FONTS, DIMENSIONS, get_primary_button_style, get_secondary_button_style,
    get_text_button_style, get_card_style, get_label_style, get_input_style,
    get_status_label_style
)
from app_constants import MAIN_APP_IDX, LOGIN_IDX


class ScriptRunner(QThread):
    """Background thread to run the downloaded automation script."""
    finished = Signal(str)  # message
    error = Signal(str)     # error message
    log = Signal(str)       # log line

    def __init__(self, script_path: str, rbpk_username: str, password: str):
        super().__init__()
        self.script_path = script_path
        self.rbpk_username = rbpk_username
        self.password = password

    def run(self):
        try:
            if not os.path.exists(self.script_path):
                self.error.emit("Script file not found")
                return

            spec = importlib.util.spec_from_file_location("rbpk_automation", self.script_path)
            automation_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(automation_module)  # type: ignore[attr-defined]

            # Prefer run_automation(username, password)
            if hasattr(automation_module, "run_automation"):
                self.log.emit("Found run_automation(...) entrypoint. Running...")
                automation_module.run_automation(self.rbpk_username, self.password)
                self.finished.emit("Automation completed successfully!")
                return

            # Fallback: try main(username, password) or main()
            if hasattr(automation_module, "main"):
                self.log.emit("No run_automation found. Trying main(...) entrypoint...")
                try:
                    automation_module.main(self.rbpk_username, self.password)
                except TypeError:
                    automation_module.main()
                self.finished.emit("Automation completed successfully!")
                return

            # Final fallback: execute as a separate process, pass creds via env and args
            self.log.emit("No suitable function found. Executing script as a subprocess...")
            env = os.environ.copy()
            env["RBPK_USERNAME"] = self.rbpk_username
            env["RBPK_PASSWORD"] = self.password

            cmd_with_args = [sys.executable, self.script_path, "--username", self.rbpk_username, "--password", self.password]
            process = subprocess.Popen(
                cmd_with_args,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env
            )

            # Stream logs
            if process.stdout is not None:
                for line in process.stdout:
                    self.log.emit(line.rstrip())
            ret = process.wait()
            if ret == 0:
                self.finished.emit("Automation completed successfully!")
            else:
                # Try running without CLI args as a last resort
                self.log.emit("Retrying without CLI args...")
                process2 = subprocess.Popen(
                    [sys.executable, self.script_path],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    bufsize=1,
                    env=env
                )
                if process2.stdout is not None:
                    for line in process2.stdout:
                        self.log.emit(line.rstrip())
                ret2 = process2.wait()
                if ret2 == 0:
                    self.finished.emit("Automation completed successfully!")
                else:
                    self.error.emit("Script exited with errors. See logs above.")
        except Exception as exc:
            self.error.emit(str(exc))


class AutomationMainPage(QWidget):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack
        self.username = None
        self.user_data = None
        self.script_path = None
        self.runner_thread = None
        self.embedded_window = None
        self.setup_ui()
        self.connect_signals()
        try:
            # Ensure cleanup on app exit as well
            from PySide6.QtWidgets import QApplication
            QApplication.instance().aboutToQuit.connect(self._cleanup_runner)
        except Exception:
            pass

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(0)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        # Make the area responsive rather than fixed size
        # scroll_area.setFixedSize(410, 660)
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

        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(5, 10, 5, 20)
        content_layout.setSpacing(20)

        self.create_header_section(content_layout)
        self.create_runner_section(content_layout)

        scroll_area.setWidget(content_widget)
        main_layout.addWidget(scroll_area)
        self.setLayout(main_layout)

    def create_header_section(self, parent_layout):
        header_card = QFrame()
        header_card.setStyleSheet(get_card_style())
        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(25, 20, 25, 20)
        header_layout.setSpacing(15)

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

        title = QLabel("🤖 RBPK Automation Runner")
        title.setStyleSheet(f"{FONTS['title']} color: {COLORS['text']};")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Running the downloaded automation script")
        subtitle.setStyleSheet(f"{FONTS['body']} color: {COLORS['text_light']};")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setWordWrap(True)

        header_layout.addLayout(nav_btn_layout)
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        parent_layout.addWidget(header_card)

    def create_runner_section(self, parent_layout):
        runner_card = QFrame()
        runner_card.setStyleSheet(get_card_style())
        runner_layout = QVBoxLayout(runner_card)
        runner_layout.setContentsMargins(25, 20, 25, 20)
        runner_layout.setSpacing(15)

        form_layout = QVBoxLayout()
        form_layout.setSpacing(12)

        username_label = QLabel("RBPK Username:")
        username_label.setStyleSheet(get_label_style())
        self.username_field = QLineEdit()
        self.username_field.setReadOnly(True)
        self.username_field.setStyleSheet(get_input_style())
        self.username_field.setFixedHeight(DIMENSIONS['input_height'])

        form_layout.addWidget(username_label)
        form_layout.addWidget(self.username_field)

        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setValue(0)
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

        self.status_label = QLabel("")
        self.status_label.setVisible(False)
        self.status_label.setStyleSheet(get_status_label_style("info"))

        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setStyleSheet(f"{FONTS['small']} color: {COLORS['text']};")
        self.log_output.setFixedHeight(180)

        # Embed container for external GUI window
        self.embed_container = QFrame()
        self.embed_container.setStyleSheet("border: 1px solid {} ; border-radius: 6px;".format(COLORS['border']))
        self.embed_layout = QVBoxLayout(self.embed_container)
        self.embed_layout.setContentsMargins(0, 0, 0, 0)
        self.embed_layout.setSpacing(0)

        # Allow the embedded container and its content to expand
        self.embed_container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        runner_layout.addLayout(form_layout)
        runner_layout.addWidget(self.progress_bar)
        runner_layout.addWidget(self.status_label)
        runner_layout.addWidget(self.log_output)
        runner_layout.addWidget(self.embed_container)

        parent_layout.addWidget(runner_card)

    def connect_signals(self):
        self.back_btn.clicked.connect(self.go_back)
        self.logout_btn.clicked.connect(self.logout)

    def set_current_user(self, username, user_data):
        self.username = username
        self.user_data = user_data

    def initialize_with(self, script_path: str, rbpk_username: str, password: str):
        """Populate fields and begin running the downloaded script."""
        self.script_path = script_path
        self.username_field.setText(rbpk_username or "")
        self.status_label.setVisible(True)
        self.status_label.setText("ℹ️ Loading automation UI...")
        self.progress_bar.setVisible(False)
        self.log_output.clear()
        self.append_log(f"Using username: {rbpk_username}")
        self.embed_script_ui(rbpk_username, password)

    def append_log(self, message: str):
        self.log_output.append(message)

    def run_script(self, rbpk_username: str, password: str):
        if not self.script_path:
            self.status_label.setText("❌ No script to run")
            self.progress_bar.setVisible(False)
            return

        self.append_log("Launching automation thread...")
        self.runner_thread = ScriptRunner(self.script_path, rbpk_username, password)
        self.runner_thread.log.connect(self.append_log)
        self.runner_thread.finished.connect(self.on_run_finished)
        self.runner_thread.error.connect(self.on_run_error)
        self.runner_thread.start()

    def embed_script_ui(self, rbpk_username: str, password: str):
        """Import the downloaded script, instantiate its GUI, and embed it here."""
        try:
            if not os.path.exists(self.script_path):
                self.status_label.setText("❌ Script file not found")
                return
            spec = importlib.util.spec_from_file_location("rbpk_automation_ui", self.script_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)  # type: ignore[attr-defined]

            if hasattr(module, "OrderAutomationApp"):
                self.append_log("Embedding OrderAutomationApp UI...")
                self.embedded_window = module.OrderAutomationApp()
                try:
                    # If the script set a fixed size, relax it for embedding
                    self.embedded_window.setMinimumSize(400, 300)
                    self.embedded_window.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                    self.embedded_window.setWindowFlags(Qt.Widget)
                except Exception:
                    pass
                # Prefill and lock username
                try:
                    self.embedded_window.user_entry.setText(rbpk_username or "")
                    self.embedded_window.user_entry.setReadOnly(True)
                except Exception:
                    pass
                # Optionally prefill password
                if password:
                    try:
                        self.embedded_window.pass_entry.setText(password)
                    except Exception:
                        pass

                self.embed_layout.addWidget(self.embedded_window)
                self.status_label.setText("✅ Automation UI ready")
            else:
                self.status_label.setText("❌ Could not find OrderAutomationApp in script")
        except Exception as exc:
            self.status_label.setText(f"❌ Failed to load UI: {exc}")

    def on_run_finished(self, message: str):
        self.progress_bar.setRange(0, 1)
        self.progress_bar.setValue(1)
        self.status_label.setText(f"✅ {message}")
        self.append_log(message)

    def on_run_error(self, error_message: str):
        self.progress_bar.setVisible(False)
        self.status_label.setText(f"❌ {error_message}")
        self.append_log(error_message)

    def go_back(self):
        self._cleanup_runner()
        if self.stack:
            self.stack.setCurrentIndex(MAIN_APP_IDX)

    def logout(self):
        self._cleanup_runner()
        if self.stack:
            self.stack.setCurrentIndex(LOGIN_IDX)

    def _cleanup_runner(self):
        try:
            # Close embedded window if any
            if self.embedded_window is not None:
                try:
                    self.embedded_window.close()
                except Exception:
                    pass
                self.embedded_window = None
            if self.runner_thread and self.runner_thread.isRunning():
                # Best-effort: let it finish naturally; do not forcibly terminate
                self.runner_thread.finished.disconnect()
                self.runner_thread.error.disconnect()
        except Exception:
            pass

        # Delete downloaded script file and temp directory (if empty)
        try:
            if self.script_path and os.path.exists(self.script_path):
                temp_dir = os.path.dirname(self.script_path)
                try:
                    os.remove(self.script_path)
                except Exception:
                    pass
                # try removing temp dir if empty
                try:
                    if temp_dir and os.path.isdir(temp_dir) and not os.listdir(temp_dir):
                        os.rmdir(temp_dir)
                except Exception:
                    pass
        except Exception:
            pass


