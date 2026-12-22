import requests
import io

def test_full_mobile_flow():
    base_url = "https://could-acne-nissan-music.trycloudflare.com"
    
    # 1. Start a session or get latest
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)"})
    
    # Let's hit the kiosk scan endpoint to generate a session
    resp = s.get(f"{base_url}/kiosk/scan")
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    print("Scan page accessed via Cloudflare successfully!")
    
    # Extract session token from response HTML or create one
    import re
    match = re.search(r'data-session-token="([a-f0-9]+)"', resp.text)
    assert match, "Could not extract session token"
    token = match.group(1)
    print(f"Extracted session token: {token}")
    
    # 2. Check mobile upload page
    upload_page = s.get(f"{base_url}/upload/{token}")
    assert upload_page.status_code == 200, f"Upload page failed with {upload_page.status_code}"
    print("Mobile upload page accessed successfully!")
    
    # 3. Simulate file upload from mobile device
    fake_pdf = b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] >>\nendobj\nxref\n0 4\n0000000000 65535 f\n0000000009 00000 n\n0000000058 00000 n\n0000000115 00000 n\ntrailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n185\n%%EOF"
    files = {"document": ("mobile_test.pdf", io.BytesIO(fake_pdf), "application/pdf")}
    upload_resp = s.post(f"{base_url}/upload/{token}", files=files, allow_redirects=True)
    print(f"Upload response status: {upload_resp.status_code}, URL: {upload_resp.url}")
    assert upload_resp.status_code == 200, f"Upload POST failed with {upload_resp.status_code}"
    print("SUCCESS: Document uploaded over Cloudflare tunnel perfectly!")

if __name__ == "__main__":
    test_full_mobile_flow()
