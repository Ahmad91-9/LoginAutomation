"""
Enhanced shared styles for the RBPK application.
Optimized for fixed window dimensions with perfect spacing.
"""

# Enhanced color palette with better contrast
COLORS = {
    "primary": "#2E86AB",           # Professional blue
    "primary_dark": "#1F5F85",     # Darker blue for hover
    "primary_light": "#4A9BC7",    # Lighter blue for accents
    "secondary": "#28A745",        # Success green
    "secondary_dark": "#1E7E34",   # Darker green
    "accent": "#DC3545",           # Error red
    "accent_dark": "#A71E2A",      # Darker red
    "warning": "#FFC107",          # Warning yellow
    "warning_dark": "#E0A800",     # Darker yellow
    "text": "#212529",             # Dark text
    "text_light": "#6C757D",       # Light gray text
    "text_muted": "#ADB5BD",       # Muted text
    "background": "#F8F9FA",       # Light background
    "card": "#FFFFFF",             # White cards
    "border": "#DEE2E6",           # Light borders
    "border_focus": "#2E86AB",     # Focus border color
    "shadow": "rgba(0, 0, 0, 0.1)", # Subtle shadow
}

# Optimized fonts for fixed window
FONTS = {
    "title": "font-family: 'Segoe UI', 'Arial'; font-size: 22px; font-weight: bold;",
    "subtitle": "font-family: 'Segoe UI', 'Arial'; font-size: 16px; font-weight: 600;",
    "body": "font-family: 'Segoe UI', 'Arial'; font-size: 14px;",
    "small": "font-family: 'Segoe UI', 'Arial'; font-size: 12px;",
    "button": "font-family: 'Segoe UI', 'Arial'; font-size: 14px; font-weight: 600;",
}

def get_input_style():
    """Enhanced input field styling with perfect dimensions."""
    return f"""
        QLineEdit {{
            border: 2px solid {COLORS['border']};
            border-radius: 8px;
            padding: 12px 16px;
            background-color: {COLORS['card']};
            color: {COLORS['text']};
            font-size: 14px;
            font-family: 'Segoe UI', Arial;
            min-height: 20px;
            max-height: 20px;
        }}
        QLineEdit:focus {{
            border: 2px solid {COLORS['border_focus']};
            background-color: {COLORS['card']};
        }}
        QLineEdit:hover {{
            border: 2px solid {COLORS['primary_light']};
        }}
        QLineEdit:disabled {{
            background-color: {COLORS['background']};
            color: {COLORS['text_muted']};
            border: 2px solid {COLORS['border']};
        }}
        QLineEdit::placeholder {{
            color: {COLORS['text_muted']};
        }}
    """

def get_primary_button_style():
    """Enhanced primary button with perfect sizing."""
    return f"""
        QPushButton {{
            background-color: {COLORS['primary']};
            color: white;
            border: none;
            border-radius: 8px;
            padding: 14px 20px;
            font-weight: 600;
            font-size: 14px;
            font-family: 'Segoe UI', Arial;
            min-height: 16px;
            max-height: 16px;
        }}
        QPushButton:hover {{
            background-color: {COLORS['primary_dark']};
            transform: translateY(-1px);
        }}
        QPushButton:pressed {{
            background-color: {COLORS['primary_dark']};
            transform: translateY(0px);
        }}
        QPushButton:disabled {{
            background-color: {COLORS['text_muted']};
            color: white;
        }}
    """

def get_secondary_button_style():
    """Enhanced secondary button styling."""
    return f"""
        QPushButton {{
            background-color: {COLORS['secondary']};
            color: white;
            border: none;
            border-radius: 8px;
            padding: 14px 20px;
            font-weight: 600;
            font-size: 14px;
            font-family: 'Segoe UI', Arial;
            min-height: 16px;
            max-height: 16px;
        }}
        QPushButton:hover {{
            background-color: {COLORS['secondary_dark']};
        }}
        QPushButton:pressed {{
            background-color: {COLORS['secondary_dark']};
        }}
        QPushButton:disabled {{
            background-color: {COLORS['text_muted']};
        }}
    """

def get_text_button_style():
    """Enhanced text button for links."""
    return f"""
        QPushButton {{
            background-color: transparent;
            color: {COLORS['primary']};
            border: none;
            padding: 8px 12px;
            text-decoration: underline;
            font-size: 13px;
            font-family: 'Segoe UI', Arial;
        }}
        QPushButton:hover {{
            color: {COLORS['primary_dark']};
            background-color: rgba(46, 134, 171, 0.1);
            border-radius: 4px;
        }}
        QPushButton:pressed {{
            color: {COLORS['primary_dark']};
        }}
    """

def get_toggle_button_style():
    """Enhanced toggle button for show/hide password."""
    return f"""
        QPushButton {{
            background-color: {COLORS['background']};
            color: {COLORS['text_light']};
            border: 1px solid {COLORS['border']};
            border-radius: 6px;
            padding: 8px 12px;
            font-size: 12px;
            font-family: 'Segoe UI', Arial;
            text-align: left;
        }}
        QPushButton:checked {{
            background-color: {COLORS['primary']};
            color: white;
            border: 1px solid {COLORS['primary']};
        }}
        QPushButton:hover {{
            background-color: {COLORS['primary_light']};
            color: white;
            border: 1px solid {COLORS['primary_light']};
        }}
    """

def get_card_style():
    """Enhanced card styling with perfect dimensions."""
    return f"""
        QFrame {{
            background-color: {COLORS['card']};
            border-radius: 12px;
            border: 1px solid {COLORS['border']};
            padding: 0px;
            margin: 10px;
        }}
    """

def get_status_label_style(status_type="info"):
    """Enhanced status labels with better colors."""
    color_map = {
        "success": COLORS['secondary'],
        "error": COLORS['accent'],
        "warning": COLORS['warning'],
        "info": COLORS['primary']
    }
    color = color_map.get(status_type, COLORS['primary'])
    
    return f"""
        QLabel {{
            color: {color};
            font-weight: 600;
            font-size: 13px;
            padding: 8px 12px;
            border-radius: 6px;
            background-color: {color}15;
            border: 1px solid {color}40;
            font-family: 'Segoe UI', Arial;
        }}
    """

def get_main_window_style():
    """Main window styling."""
    return f"""
        QMainWindow {{
            background-color: {COLORS['background']};
        }}
        QWidget {{
            background-color: {COLORS['background']};
            color: {COLORS['text']};
            font-family: 'Segoe UI', Arial;
        }}
    """

def get_label_style():
    """Form label styling."""
    return f"""
        QLabel {{
            color: {COLORS['text']};
            font-weight: 600;
            font-size: 13px;
            font-family: 'Segoe UI', Arial;
            padding: 2px 0px;
        }}
    """

def get_divider_style():
    """Divider line styling."""
    return f"""
        QFrame {{
            background-color: {COLORS['border']};
            max-height: 1px;
            border: none;
        }}
    """

# Animation durations
ANIMATION = {
    "fast": 150,
    "normal": 300,
    "slow": 500,
}

# Fixed dimensions for consistent layout
DIMENSIONS = {
    "window_width": 450,
    "window_height": 700,
    "input_height": 44,
    "button_height": 44,
    "card_padding": 30,
    "form_spacing": 16,
}