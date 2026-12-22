import sys
import os
import subprocess

# Auto-detect project virtual environment if dependencies are missing in current Python
_project_dir = os.path.dirname(os.path.abspath(__file__))
_venv_python = os.path.join(_project_dir, "venv", "Scripts", "python.exe")
if os.path.exists(_venv_python) and os.path.normcase(sys.executable) != os.path.normcase(_venv_python):
    try:
        import flask
    except ImportError:
        try:
            sys.exit(subprocess.call([_venv_python] + sys.argv, cwd=_project_dir))
        except KeyboardInterrupt:
            sys.exit(0)

from app import create_app
from config import Config
from scripts.init_db import init_database
from scripts.create_sample_docs import generate_sample_documents

def main():
    args = sys.argv[1:]
    command = args[0].lower() if args else "runserver"

    if command in ("runserver", "run", "start"):
        port = int(args[1]) if len(args) > 1 and args[1].isdigit() else Config.SERVER_PORT
        app = create_app()
        
        # Check or start mobile tunnel
        tunnel_url = None
        try:
            from services.tunnel_service import TunnelService
            tunnel_url = TunnelService.get_tunnel_url(auto_start=True, port=port)
        except Exception as e:
            print(f"  [Tunnel Notice] {e}")

        print("=" * 70)
        print("  AI-BASED INTELLIGENT AUTOMATIC PRINTING MACHINE")
        print(f"  Kiosk Interface : http://localhost:{port}")
        print(f"  Mobile Wi-Fi URL: {Config.get_lan_url()}")
        if tunnel_url:
            print(f"  Mobile Cloud URL: {tunnel_url} (Works on 4G/5G & All Wi-Fi)")
        print(f"  Admin Dashboard : http://localhost:{port}/admin/login")
        print(f"  Default Admin   : {Config.ADMIN_USERNAME} / {Config.ADMIN_PASSWORD}")
        print("=" * 70)
        app.run(host=Config.SERVER_HOST, port=port, debug=True)

    elif command in ("initdb", "init-db", "migrate"):
        init_database()

    elif command in ("sampledocs", "samples"):
        generate_sample_documents()

    elif command in ("test", "pytest"):
        import pytest
        sys.exit(pytest.main(["-v"]))

    else:
        print("Usage:")
        print("  python manage.py runserver [port]   - Run Flask development server")
        print("  python manage.py initdb             - Initialize database schema and seeds")
        print("  python manage.py sampledocs         - Generate sample test PDFs and images")
        print("  python manage.py test               - Run all automated tests")

if __name__ == "__main__":
    main()
