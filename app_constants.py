"""
Application constants for the RBPK Authentication System.
Renamed to avoid conflict with Python's constants package.
"""

# Page indices for stacked widget navigation
LOGIN_IDX = 0
REGISTER_IDX = 1
MAIN_APP_IDX = 2
MEMBERSHIP_IDX = 3
AUTOMATION_IDX = 4
AUTOMATION_MAIN_IDX = 5

# Page names for clarity
PAGE_NAMES = {
    LOGIN_IDX: "Login",
    REGISTER_IDX: "Register", 
    MAIN_APP_IDX: "Main Application",
    MEMBERSHIP_IDX: "Membership",
    AUTOMATION_IDX: "Automation",
    AUTOMATION_MAIN_IDX: "Automation Runner"
}

# Membership configuration
MEMBERSHIP_PLANS = {
    "basic": {
        "name": "Basic Membership",
        "price": 19.99,
        "duration": "monthly",
        "features": [
            "Access to basic RBPK tools",
            "Email support",
            "Basic analytics",
            "5 referral tracking slots"
        ]
    },
    "premium": {
        "name": "Premium Membership", 
        "price": 49.99,
        "duration": "monthly",
        "features": [
            "Full access to all RBPK tools",
            "Priority email & chat support",
            "Advanced analytics & reporting",
            "Unlimited referral tracking",
            "Custom dashboard themes",
            "API access",
            "Early access to new features"
        ]
    },
    "enterprise": {
        "name": "Enterprise Membership",
        "price": 99.99, 
        "duration": "monthly",
        "features": [
            "Everything in Premium",
            "Dedicated account manager",
            "Custom integrations",
            "White-label solutions",
            "Advanced security features",
            "Custom training sessions",
            "24/7 phone support"
        ]
    }
}

# Application settings
APP_CONFIG = {
    "app_name": "RBPK Authentication System",
    "version": "2.0.0",
    "window_size": (450, 700),
    "min_username_length": 3,
    "min_password_length": 6,
    "verification_code_length": 6,
    "status_clear_timeout": 5000,  # milliseconds
}

# Contact information
CONTACT_INFO = {
    "support_phone": "+92314573695",
    "support_email": "support@rbpk.com",
    "website": "https://rbpk.com"
}

# Navigation helpers
def get_page_name(index):
    """Get human-readable page name from index."""
    return PAGE_NAMES.get(index, f"Page {index}")

def is_valid_page_index(index):
    """Check if page index is valid."""
    return index in PAGE_NAMES

# Membership helpers
def get_membership_plan(plan_name):
    """Get membership plan details by name."""
    return MEMBERSHIP_PLANS.get(plan_name.lower())

def get_all_plans():
    """Get all available membership plans."""
    return list(MEMBERSHIP_PLANS.keys())