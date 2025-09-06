# Overview

RBPK is a desktop membership management and automation platform built with PySide6. The application provides user authentication, tiered membership subscriptions, referral tracking, and automation tools through a modern Qt-based interface. It serves as a comprehensive business platform for managing user accounts, processing memberships, and delivering automation services to paying customers.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
The application uses PySide6 (Qt for Python) with a fixed 450x700 pixel window design. Navigation is implemented through a QStackedWidget system that manages five distinct pages: Login, Registration, Main Dashboard, Membership Plans, and Automation Tools. The UI follows a card-based design pattern with centralized styling through a dedicated styles.py module that defines consistent colors, typography, and component behaviors across all interfaces.

## Authentication System
User authentication relies on SHA-256 password hashing for security and SMTP-based email verification for account activation. The system implements client-side validation for email formats, password strength requirements, and username constraints. Session management is handled through UI state tracking and user data persistence in Firebase.

## Database Architecture
Firebase Firestore serves as the primary database for storing user accounts, authentication records, membership information, and referral tracking data. The application connects to Firebase using service account credentials (serviceAccountKey.json) for server-side operations. User documents contain email addresses, hashed passwords, verification status, membership tiers, and referral analytics.

## Membership Management
The platform implements a three-tier subscription model: Basic ($19.99), Premium ($49.99), and Enterprise ($99.99) memberships with distinct feature sets. Access control is enforced through membership-based routing where premium users access the main dashboard while free users are directed to upgrade pages. Premium features include unlimited referral tracking, advanced analytics, API access, and automation tools.

## Automation Features
The automation system downloads and executes scripts dynamically from external repositories using QThread-based background processing to maintain UI responsiveness. Progress tracking provides real-time feedback for script downloads and execution. The automation module supports external script integration for business process automation.

## Network Management
The application includes comprehensive network handling with socket-based internet connectivity checking before Firebase operations. Error handling covers network failures, Firebase connectivity issues, and external service timeouts. GitHub integration enables dynamic script downloading for automation features.

# External Dependencies

## Firebase Services
- **Firebase Firestore**: Primary database for user data, authentication, and membership records
- **Firebase Admin SDK**: Server-side authentication and database operations using service account credentials
- **Project ID**: rbpkorderdb with dedicated service account authentication

## Email Services
- **SMTP Integration**: Gmail SMTP server for account verification emails and user notifications
- **Email Validation**: Client-side email format validation and server-side delivery confirmation

## Python Packages
- **PySide6**: Qt framework for desktop GUI development and cross-platform compatibility
- **requests**: HTTP client for external API calls and script downloading
- **firebase-admin**: Official Firebase SDK for Python server applications
- **hashlib**: Built-in Python library for SHA-256 password hashing

## External Repositories
- **GitHub Integration**: Dynamic script downloading from external repositories for automation features
- **Script Execution**: Temporary file management for downloaded automation scripts