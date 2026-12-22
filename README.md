# AI-Based Intelligent Automatic Printing Machine
**Final-Year College Capstone Project** &bull; **Self-Service Autonomous Printing System**

---

## 1. Executive Summary

The **AI-Based Intelligent Automatic Printing Machine** is an autonomous, self-service kiosk system designed to modernize public and campus printing. Users interact with a touchscreen kiosk, scan a dynamic QR code using their smartphone, upload documents wirelessly over local Wi-Fi, view automated **AI document quality & sensitive information analysis**, customize print settings, complete payment verification, and automatically collect their physical printouts from a connected printer.

The system completely eliminates the need for USB thumb drives (preventing campus malware transmission), personal computers, or manual operator assistance.

---

## 2. System Architecture

```mermaid
graph TD
    subgraph ClientLayer["Frontend & User Interaction Layer"]
        KioskScreen["Kiosk Touchscreen Display (1080p Glassmorphic UI)"]
        MobilePhone["User Smartphone (Mobile Web Interface)"]
    end

    subgraph ServerLayer["Backend & Intelligence Layer (Python / Flask)"]
        FlaskRouter["Flask Application & Session Manager"]
        QREngine["Dynamic QR Generator (Session & UPI Payloads)"]
        AIEngine["AI Document Quality & Sensitivity Engine (OpenCV / PyPDF / OCR)"]
        PricingEngine["Dynamic Tariff & Duplex Calculator"]
        PaymentGateway["Payment Verification Service (Demo Simulator / Razorpay)"]
        SpoolerEngine["Asynchronous Hardware Print Spooler (Win32Print / Demo)"]
    end

    subgraph DataLayer["Persistence & Hardware Layer"]
        MySQLDB[("MySQL Database / SQLite Fallback")]
        PhysicalPrinter["Connected Printer (Windows OS Driver)"]
    end

    KioskScreen -->|Generate Access Session| FlaskRouter
    FlaskRouter -->|Render Dynamic QR| KioskScreen
    MobilePhone -->|Scan QR & Upload File| FlaskRouter
    FlaskRouter -->|Run Quality & Security Analysis| AIEngine
    FlaskRouter -->|Calculate Cost per Page & Duplex| PricingEngine
    MobilePhone -->|Submit Payment| PaymentGateway
    PaymentGateway -->|Verify Payment Idempotently| FlaskRouter
    FlaskRouter -->|Dispatch Spool Job| SpoolerEngine
    SpoolerEngine -->|Stream Pages to Tray| PhysicalPrinter
    FlaskRouter <-->|Audit & Transaction Records| MySQLDB
```

---

## 3. End-to-End Workflow Flowchart

```mermaid
sequenceDiagram
    autonumber
    actor User as Student / User
    participant Kiosk as Kiosk Touchscreen
    participant Mobile as Smartphone Browser
    participant Server as Flask Backend
    participant AI as AI Document Engine
    participant Pay as Payment Service
    participant Printer as Print Spooler

    Kiosk->>Server: 1. Touch to Start (Init Session)
    Server->>Kiosk: 2. Display Access QR Code (LAN URL + Session Token)
    User->>Mobile: 3. Scan QR Code with Phone Camera
    Mobile->>Server: 4. Open Mobile Upload Page
    User->>Mobile: 5. Select & Upload PDF / Scanned Image
    Server->>AI: 6. Inspect Dimensions, Sharpness, Blank Pages & Sensitive Data
    AI-->>Server: 7. Structured Analysis Report
    Server-->>Mobile: 8. Render Document Preview & AI Warnings
    Server-->>Kiosk: 8b. Real-time Kiosk Sync (Displays Document)
    User->>Mobile: 9. Select Copies, Color Mode, Duplex (Double-Sided)
    Server->>Server: 10. Recalculate Dynamic Tariff
    User->>Mobile: 11. Authorize Payment (Demo Simulator / UPI)
    Mobile->>Pay: 12. Submit Transaction
    Pay-->>Server: 13. Idempotent Payment Verification
    Server->>Printer: 14. Dispatch Job to Printer Spooler
    Printer-->>Kiosk: 15. Live Spooling Progress (0% -> 100%)
    Printer-->>Mobile: 15b. Mobile Live Status Tracking
    Printer->>User: 16. Physical Paper Output in Tray
    Kiosk->>Kiosk: 17. Display Receipt & Auto-Reset Countdown
```

---

## 4. Database Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    ACCESS_SESSIONS ||--o{ PRINT_JOBS : initiates
    PRINT_JOBS ||--o{ PAYMENT_TRANSACTIONS : requires
    ADMIN_USERS ||--o{ SYSTEM_LOGS : audits

    ACCESS_SESSIONS {
        int id PK
        string session_token UK
        string status
        datetime created_at
        datetime expires_at
        string client_ip
        string user_agent
    }

    PRINT_JOBS {
        int id PK
        string job_reference UK
        int session_id FK
        string original_filename
        string stored_filename
        string file_path
        string file_type
        int file_size_bytes
        int page_count
        float page_width_mm
        float page_height_mm
        string orientation
        int color_pages_count
        int bw_pages_count
        text blank_pages_json
        float blur_score
        string quality_rating
        float skew_angle
        text sensitive_data_json
        int copies
        string page_range
        int pages_to_print_count
        string color_mode
        string duplex_mode
        float base_cost
        float duplex_discount
        float total_cost
        string status
        int progress_percent
        string printer_used
        datetime created_at
        datetime printed_at
    }

    PAYMENT_TRANSACTIONS {
        int id PK
        int job_id FK
        string transaction_reference UK
        string order_id
        string payment_mode
        float amount
        string currency
        string status
        text provider_response_json
        datetime verified_at
        datetime created_at
    }

    PRICING_CONFIGS {
        int id PK
        float bw_price_per_page
        float color_price_per_page
        float duplex_discount_percent
        float min_charge
        datetime updated_at
        string updated_by
    }

    ADMIN_USERS {
        int id PK
        string username UK
        string password_hash
        string role
        datetime created_at
        datetime last_login
    }

    SYSTEM_LOGS {
        int id PK
        string level
        string module
        text message
        string job_reference
        string session_token
        string ip_address
        datetime timestamp
    }
```

---

## 5. Technology Stack

| Layer | Component | Technologies Used |
|---|---|---|
| **Backend** | Framework | Python 3.10+ / Python 3.14, Flask 3.1, Werkzeug |
| **Database** | ORM & DB | MySQL 8.0 (with automatic SQLite fallback), SQLAlchemy 2.0, PyMySQL |
| **Frontend** | Kiosk & Mobile | HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.3, Bootstrap Icons, Google Fonts (Outfit, Inter) |
| **Document AI** | Computer Vision | OpenCV 5.0 (Laplacian blur variance, deskew estimation, color saturation analysis) |
| **PDF Processing** | Engine | Pure-Python `pypdf` (zero OS binary restrictions) & Pillow (`PIL`) |
| **OCR** | Text Extraction | Tesseract OCR (`pytesseract`) with native PDF stream fallback |
| **QR Code** | Connectivity | Python `qrcode[pil]` with base64 Data URI rendering |
| **Printing** | Hardware | Windows `win32print` API + Safe Multi-Stage Demo Spooler Simulation |
| **Payment** | Verification | Demo Payment Sandbox (Examiner Mode) + Razorpay Gateway HMAC-SHA256 API |
| **Testing** | QA | `pytest` 9.1 (23 automated unit & integration tests) |

---

## 6. Features & AI Capabilities

### Core Features
- **Touchscreen Kiosk Interface**: High-contrast glassmorphic dark theme (`#0F172A`) with digital clock, animated status rings, and touchscreen touch targets.
- **Touchless QR Upload**: Dynamic session generation with 15-minute expiration countdown. Scanning QR over Wi-Fi connects smartphone seamlessly.
- **Dynamic Tariff Engine**:
  - Black & White rate: Configurable (default `₹2.00` per page side).
  - Color rate: Configurable (default `₹10.00` per page side).
  - Duplex Paper-Saving Discount: Configurable (default `10%` discount applied to front-and-back printing).
  - Copies multiplier and robust page-range parser (e.g. `all`, `1-3`, `1, 4, 7-9`).
- **Live Sync Between Kiosk & Phone**: Polling heartbeat syncs upload, settings changes, and payment status between phone and kiosk in real-time.
- **Protected Administrator Dashboard**:
  - Live telemetry: total jobs, revenue collected, success rate, and active sessions.
  - Job inspection modal showing file metadata, AI metrics, and timestamps.
  - Real-time tariff editor (save new rates without restarting server).
  - Printer configuration (switch between Demo Spooler and physical OS printers).
  - System audit logs viewer with level filtering (INFO, WARNING, ERROR).
  - One-click retention cleanup for expired sessions and unprinted temporary files.

### Document AI Analysis Engine
1. **Document Geometry**: Extracts page count, width, height in millimeters, and detects orientation (Portrait vs Landscape).
2. **Sharpness & Blur Detection**: Uses OpenCV Laplacian variance:
   $$\sigma^2 = \text{Var}(\nabla^2 f(x, y))$$
   Categorizes scans as **Crisp** ($>250$), **Good** ($80-250$), **Fair** ($35-80$), or **Blurry Scan** ($<35$).
3. **Blank Page Detection**: Analyzes pixel intensity thresholds. Pages with $<0.2\%$ content density trigger an empty-page warning.
4. **Color vs Grayscale Classification**: Computes color saturation channel divergence across RGB components:
   $$\Delta_{\text{color}} = |R - G| + |G - B| + |B - R|$$
   Accurately tallies the number of genuine color pages versus black-and-white pages.
5. **Sensitive Personal Data Protection**:
   Scans text layers and OCR streams using regex patterns for:
   - Email addresses (e.g., `user@example.com` $\rightarrow$ `us***@example.com`)
   - Indian Phone numbers (`+91 9876543210` $\rightarrow$ `+91 987****210`)
   - Aadhaar numbers (`1234 5678 9012` $\rightarrow$ `**** **** 9012`)
   - PAN Card identifiers (`ABCDE1234F` $\rightarrow$ `AB***F`)
   - Credit card patterns
   Displays privacy alerts to the user before printing.

---

## 7. Installation & Quick Start (Windows)

### Prerequisites
- Python 3.10 or higher installed (Python 3.14 supported).
- Git installed (optional).
- MySQL Server (optional; local SQLite is automatically used if MySQL is not running).

### Step 1: Open Terminal in Project Directory
```powershell
cd C:\Users\aroma\Desktop\PROJECT
```

### Step 2: Activate the Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```
*(If script execution is disabled in PowerShell, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first).*

### Step 3: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 4: Initialize Database & Sample Documents
```powershell
python scripts/init_db.py
python scripts/create_sample_docs.py
```

### Step 5: Start the Flask Application
```powershell
python app.py
```
Output banner will display:
```
======================================================================
  AI-BASED INTELLIGENT AUTOMATIC PRINTING MACHINE
  Kiosk Interface : http://localhost:5000
  Mobile Wi-Fi URL: http://192.168.x.x:5000
  Admin Dashboard : http://localhost:5000/admin/login
  Default Admin   : admin / Admin@123
======================================================================
```

---

## 8. Connecting a Smartphone over Local Wi-Fi

1. **Connect Smartphone to the Same Wi-Fi Network** as the kiosk host computer (or connect phone to host computer's Mobile Hotspot).
2. Open `http://localhost:5000` on the kiosk computer monitor.
3. Click **"TAP SCREEN TO START"** to enter the QR code page.
4. The QR code dynamically encodes your host computer's LAN IP (e.g. `http://192.168.220.4:5000/upload/<session_token>`).
5. Open your smartphone camera and scan the QR code.
6. The mobile document upload page opens directly on your phone!

---

## 9. Printer Configuration (Physical vs Demo)

The system includes two operational modes:

### Safe Demo Simulated Spooler (Default for Viva / Testing)
- Safely simulates page spooling, progress updates, and completion without requiring physical paper or ink.
- Displays live step-by-step progress on kiosk:
  `QUEUED` (10%) $\rightarrow$ `SPOOLING` (25%) $\rightarrow$ `PRINTING page 1/N` (65%) $\rightarrow$ `PRINTING page N/N` (95%) $\rightarrow$ `COMPLETED` (100%).

### Physical Windows Printer Integration
1. Log in to the Admin Dashboard (`http://localhost:5000/admin/login`).
2. Navigate to **"Printer Config"**.
3. Select **"Physical OS Printer"** mode.
4. Select your connected printer from the dropdown (e.g. `Microsoft Print to PDF`, `HP LaserJet`, `Canon PIXMA`, `Epson EcoTank`).
5. Click **"Apply Printer Configuration"**.
6. When payment is verified, the system invokes the Windows printing subsystem via `win32api.ShellExecute(0, "printto", ...)`.

---

## 10. Payment Modes (Demo vs Real Gateway)

### Mode 1: Safe Demo Payment Mode (Default)
- Configured in `.env`: `PAYMENT_MODE=demo`.
- In Demo mode:
  - Mobile payment screen displays simulated UPI apps (Google Pay, PhonePe, Paytm, BHIM).
  - Tapping **"Simulate Successful Payment"** completes the transaction instantly without charging real money.
  - Transactions are clearly recorded in the audit log as `demo_simulator`.
  - Printing is blocked until this verification completes.

### Mode 2: Real Razorpay Gateway
1. Create a Razorpay account at [https://razorpay.com](https://razorpay.com).
2. Obtain your `Key ID` and `Key Secret`.
3. In `.env`:
   ```ini
   PAYMENT_MODE=real
   RAZORPAY_KEY_ID=rzp_test_your_key_id
   RAZORPAY_KEY_SECRET=your_key_secret
   ```
4. Restart `python app.py`. Orders and signatures will be verified server-side using HMAC-SHA256.

---

## 11. Running Automated Tests

Run the complete test suite with `pytest`:
```powershell
.\venv\Scripts\pytest -v
```

### Test Coverage Summary:
- `test_validation.py`: MIME type inspection, file extension whitelist, size constraints, magic byte validation.
- `test_pricing.py`: Page range parser, dynamic calculation, duplex discounts, copies multiplier, verification that prices are not hardcoded.
- `test_pdf_analysis.py`: PyPDF geometry inspection, blur estimation, blank page detection, sensitive data pattern detection.
- `test_payment.py`: Order generation, server-side verification, idempotency protection.
- `test_printer.py`: Spooler queuing, status lifecycle transitions.
- `test_admin.py`: Password hashing (Werkzeug), authentication, protected routes.
- `test_live_workflow.py`: Live end-to-end integration across all 7 workflow stages.

---

## 12. Final-Year Project Demonstration Checklist & Viva Q&A

### Demonstration Checklist
- [x] Launch Flask backend server with active LAN detection.
- [x] Kiosk Welcome Screen displays live clock, system ready pill, and current tariff.
- [x] Click "Tap to Start": Dynamic QR code generated with 15-minute countdown.
- [x] Mobile Upload: Upload `sample_sensitive_data.pdf` from smartphone or browser.
- [x] Document Analysis: Inspect page count, dimensions, and sensitive data warnings.
- [x] Print Configuration: Adjust copies (e.g. 2 copies), select Duplex mode, observe dynamic price update.
- [x] Payment Screen: Displays QR code and Demo Simulator mode.
- [x] Payment Authorization: Tap "Simulate Successful Payment".
- [x] Printing Spooler: Kiosk screen animates from Spooling to Printing (page by page) to Completed.
- [x] Output Tray: Completion screen displays reference number and 15-second auto-reset timer.
- [x] Admin Portal: Log in at `/admin/login`, inspect metrics, edit tariff rates, and trigger cleanup.

### Viva Q&A Guide
**Q1: Why is this system safer than traditional cyber cafe or college printing?**  
*Answer:* Traditional printing requires users to insert USB flash drives into public computers, which frequently spreads worms and Trojans. This system is touchless and uses temporary access sessions that automatically purge uploaded documents after printing.

**Q2: How does the AI blank page detection work?**  
*Answer:* Each page is analyzed for pixel intensity. In digital or scanned documents, we calculate the non-white pixel density. If fewer than 0.2% of pixels are dark/text, the page is flagged as potentially blank to prevent unnecessary charges.

**Q3: How does duplex discount calculation work?**  
*Answer:* When duplex is selected, pages are printed front-and-back on physical paper sheets ($\lceil \text{Pages} / 2 \rceil$). A configurable discount (default 10%) is deducted from the base cost to reward paper conservation.

**Q4: How do you prevent duplicate printing if a user refreshes the page?**  
*Answer:* The print spooler service enforces strict idempotency. Once a job enters `SPOOLING`, `PRINTING`, or `COMPLETED`, repeated requests are rejected.
