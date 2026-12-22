import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from models import db
from models.admin_model import AdminUser
from models.pricing_model import PricingConfig
from models.log_model import SystemLog
from config import Config

def init_database():
    """Initializes the database schema and default records."""
    print("=" * 60)
    print("AI-BASED INTELLIGENT AUTOMATIC PRINTING MACHINE")
    print("Database Initialization Script")
    print("=" * 60)

    app = create_app()
    with app.app_context():
        print(f"Connecting to: {app.config['SQLALCHEMY_DATABASE_URI']}")
        try:
            db.create_all()
            print("[+] Database tables verified / created successfully.")

            # Seed default admin user
            admin = AdminUser.ensure_default_admin(
                username=Config.ADMIN_USERNAME,
                password=Config.ADMIN_PASSWORD
            )
            print(f"[+] Default Admin account verified: '{admin.username}'")

            # Seed default pricing config
            pricing = PricingConfig.get_active()
            print("[+] Active Printing Tariff verified:")
            print(f"    - B&W Rate     : INR {pricing.bw_price_per_page:.2f}/page")
            print(f"    - Color Rate   : INR {pricing.color_price_per_page:.2f}/page")
            print(f"    - Duplex Disc  : {pricing.duplex_discount_percent:.0f}%")
            print(f"    - Min Charge   : INR {pricing.min_charge:.2f}")

            SystemLog.log("INFO", "SYSTEM", "Database schema initialized via init_db.py")
            print("[+] Initialization completed successfully!")
            print("=" * 60)

        except Exception as e:
            print(f"[-] Database initialization error: {e}", file=sys.stderr)
            sys.exit(1)

if __name__ == '__main__':
    init_database()
