import os
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from config import Config
from models import db
from models.admin_model import AdminUser
from models.pricing_model import PricingConfig
from routes import kiosk_bp, mobile_bp, admin_bp, api_bp

def create_app(config_class=Config):
    """Application factory for AI-Based Intelligent Automatic Printing Machine."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Enable Cross-Origin Resource Sharing for API routes
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize SQLAlchemy database
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(kiosk_bp)
    app.register_blueprint(mobile_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)

    # Global Template Context
    @app.context_processor
    def inject_global_vars():
        return {
            'app_title': 'AI Automatic Print Kiosk',
            'lan_ip': Config.LAN_IP,
            'server_port': Config.SERVER_PORT,
            'base_url': Config.BASE_URL,
            'payment_mode': Config.PAYMENT_MODE,
            'printer_mode': Config.PRINTER_MODE
        }

    # Custom Error Handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404

    @app.errorhandler(413)
    def request_entity_too_large(error):
        return jsonify({'error': 'File too large. Maximum allowed size is 25MB.'}), 413

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500

    # Initialize Database Schema & Default Records
    with app.app_context():
        # Ensure uploads and preview directories exist
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        os.makedirs(os.path.join(Config.UPLOAD_FOLDER, 'previews'), exist_ok=True)

        try:
            db.create_all()
            # Seed default admin user if not present
            AdminUser.ensure_default_admin(
                username=Config.ADMIN_USERNAME,
                password=Config.ADMIN_PASSWORD
            )
            # Ensure default pricing table initialized
            PricingConfig.get_active()
            print("[Database] Schema synchronized and default seeds verified.")
        except Exception as e:
            print(f"[Database Error] Table initialization notice: {e}")

    return app

if __name__ == '__main__':
    app = create_app()
    
    tunnel_url = None
    try:
        from services.tunnel_service import TunnelService
        tunnel_url = TunnelService.get_tunnel_url(auto_start=True, port=Config.SERVER_PORT)
    except Exception as e:
        print(f"  [Tunnel Notice] {e}")

    print("=" * 70)
    print("  AI-BASED INTELLIGENT AUTOMATIC PRINTING MACHINE")
    print(f"  Kiosk Interface : http://localhost:{Config.SERVER_PORT}")
    print(f"  Mobile Wi-Fi URL: {Config.get_lan_url()}")
    if tunnel_url:
        print(f"  Mobile Cloud URL: {tunnel_url} (Works on 4G/5G & All Wi-Fi)")
    print(f"  Admin Dashboard : http://localhost:{Config.SERVER_PORT}/admin/login")
    print(f"  Default Admin   : {Config.ADMIN_USERNAME} / {Config.ADMIN_PASSWORD}")
    print("=" * 70)
    app.run(host=Config.SERVER_HOST, port=Config.SERVER_PORT, debug=True)
