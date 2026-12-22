import os
import socket
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

def get_lan_ip():
    """Detect local LAN IP for QR code and mobile access over same Wi-Fi."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.5)
        # Doesn't need to actually send packets, used to determine outbound interface
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'

class Config:
    """Base application configuration."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'default-college-project-secret-key-2026')
    BASE_DIR = BASE_DIR
    UPLOAD_FOLDER = os.path.join(BASE_DIR, os.getenv('UPLOAD_FOLDER', 'uploads'))
    MAX_CONTENT_LENGTH = int(os.getenv('MAX_CONTENT_LENGTH_MB', 25)) * 1024 * 1024
    ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg'}
    
    # Session & Cleanup
    SESSION_EXPIRY_MINUTES = int(os.getenv('SESSION_EXPIRY_MINUTES', 15))
    CLEANUP_RETENTION_HOURS = int(os.getenv('CLEANUP_RETENTION_HOURS', 24))
    
    # Server & Network
    SERVER_HOST = os.getenv('SERVER_HOST', '0.0.0.0')
    SERVER_PORT = int(os.getenv('SERVER_PORT', 5000))
    LAN_IP = get_lan_ip()
    
    # Explicit or auto-generated base URL for QR codes
    CUSTOM_BASE_URL = os.getenv('BASE_URL', '').strip()
    if CUSTOM_BASE_URL:
        BASE_URL = CUSTOM_BASE_URL.rstrip('/')
    else:
        try:
            from services.tunnel_service import TunnelService
            _tunnel = TunnelService.get_tunnel_url(auto_start=False)
            BASE_URL = _tunnel if _tunnel else f"http://{LAN_IP}:{SERVER_PORT}"
        except Exception:
            BASE_URL = f"http://{LAN_IP}:{SERVER_PORT}"

    @classmethod
    def get_lan_url(cls):
        return f"http://{cls.LAN_IP}:{cls.SERVER_PORT}"

    @classmethod
    def get_localhost_url(cls):
        return f"http://127.0.0.1:{cls.SERVER_PORT}"

    @classmethod
    def get_base_url(cls):
        """Dynamically return the best active base URL (Tunnel -> LAN -> Localhost)."""
        if cls.CUSTOM_BASE_URL:
            return cls.CUSTOM_BASE_URL.rstrip('/')
        tunnel = cls.get_tunnel_url()
        if tunnel:
            return tunnel
        return cls.get_lan_url()

    @classmethod
    def get_tunnel_url(cls):
        try:
            from services.tunnel_service import TunnelService
            return TunnelService.get_tunnel_url(auto_start=True, port=cls.SERVER_PORT)
        except Exception:
            return None
        
    # Database Configuration: MySQL with automatic SQLite fallback
    MYSQL_HOST = os.getenv('MYSQL_HOST', '127.0.0.1')
    MYSQL_PORT = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_USER = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'root')
    MYSQL_DB = os.getenv('MYSQL_DB', 'ai_printing_machine')
    
    CUSTOM_DB_URL = os.getenv('DATABASE_URL', '')
    if CUSTOM_DB_URL:
        SQLALCHEMY_DATABASE_URI = CUSTOM_DB_URL
    else:
        # Check if MySQL host is listening; if not, use SQLite fallback
        mysql_url = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
        try:
            # Use 127.0.0.1 for local check to prevent NetBIOS/IPv6 delay
            target_host = '127.0.0.1' if MYSQL_HOST in {'localhost', '127.0.0.1'} else MYSQL_HOST
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.2)
            is_open = sock.connect_ex((target_host, MYSQL_PORT)) == 0
            sock.close()
            if is_open:
                SQLALCHEMY_DATABASE_URI = mysql_url
            else:
                sqlite_path = Path(BASE_DIR / 'printing_machine.db').as_posix()
                SQLALCHEMY_DATABASE_URI = f"sqlite:///{sqlite_path}"
        except Exception:
            sqlite_path = Path(BASE_DIR / 'printing_machine.db').as_posix()
            SQLALCHEMY_DATABASE_URI = f"sqlite:///{sqlite_path}"
            
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Payment Gateway Configuration
    PAYMENT_MODE = os.getenv('PAYMENT_MODE', 'demo').lower()  # 'demo' or 'real'
    RAZORPAY_KEY_ID = os.getenv('RAZORPAY_KEY_ID', '')
    RAZORPAY_KEY_SECRET = os.getenv('RAZORPAY_KEY_SECRET', '')
    RAZORPAY_WEBHOOK_SECRET = os.getenv('RAZORPAY_WEBHOOK_SECRET', '')
    
    # Printer Configuration
    PRINTER_MODE = os.getenv('PRINTER_MODE', 'demo').lower()  # 'demo' or 'physical'
    PHYSICAL_PRINTER_NAME = os.getenv('PHYSICAL_PRINTER_NAME', 'Microsoft Print to PDF')
    
    # OCR & AI Configuration
    TESSERACT_CMD = os.getenv('TESSERACT_CMD', '')
    
    # Admin Credentials
    ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
    ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'Admin@123')
    
    # Pricing Defaults (INR)
    DEFAULT_PRICING = {
        'bw_price_per_page': 2.00,
        'color_price_per_page': 10.00,
        'duplex_discount_percent': 10.0,
        'min_charge': 2.00
    }
