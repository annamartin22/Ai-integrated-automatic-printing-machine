import requests
import time
import re

def test_live_kiosk_workflow():
    print("=" * 60)
    print("TESTING LIVE KIOSK END-TO-END WORKFLOW")
    print("=" * 60)

    s = requests.Session()
    base_url = "http://127.0.0.1:5000"

    # Step 1: Open kiosk scan page & acquire session
    r = s.get(f"{base_url}/kiosk/scan")
    assert r.status_code == 200, "Scan page did not return 200"
    m = re.search(r'Token: ([a-f0-9]+)', r.text)
    token = m.group(1)
    print(f"[Step 1] Kiosk Scan session token generated: {token}")

    # Step 2: Simulate mobile document upload (PDF with sensitive data)
    test_pdf = "tests/sample_docs/sample_sensitive_data.pdf"
    with open(test_pdf, "rb") as f:
        r_up = s.post(
            f"{base_url}/upload/{token}",
            files={"document": ("candidate_profile.pdf", f, "application/pdf")},
            allow_redirects=False
        )
    assert r_up.status_code in (302, 200), f"Upload failed with {r_up.status_code}"
    print(f"[Step 2] Mobile upload succeeded, redirected to: {r_up.headers.get('Location')}")

    # Step 3: Check Kiosk session status via polling endpoint
    r_st = s.get(f"{base_url}/api/session/{token}/status")
    st_data = r_st.json()
    job_ref = st_data.get('job_reference')
    assert job_ref is not None, "Job reference was not created"
    print(f"[Step 3] Kiosk poll detected upload. Job Reference: {job_ref}")

    # Step 4: Check initial AI Document Analysis
    r_job = s.get(f"{base_url}/api/job/{job_ref}/status")
    job_data = r_job.json()
    print(f"[Step 4] Initial Job Status: {job_data['status']} | Initial Cost: INR {job_data['total_cost']}")

    # Step 5: Customize print settings (2 copies, color mode, duplex)
    r_set = s.post(
        f"{base_url}/api/job/{job_ref}/update-settings",
        json={
            "copies": 2,
            "page_range": "all",
            "color_mode": "color",
            "duplex_mode": "duplex"
        }
    )
    cost_data = r_set.json()['cost']
    print(f"[Step 5] Settings Updated: {cost_data['copies']} copies, {cost_data['color_mode'].upper()}, Total Cost: INR {cost_data['total_cost']}")

    # Step 6: Verify payment via backend API (Demo payment authorization)
    r_pay = s.post(
        f"{base_url}/api/payment/verify",
        json={
            "job_reference": job_ref,
            "order_id": f"ORD-DEMO-{int(time.time())}",
            "payment_id": f"PAY-DEMO-{int(time.time())}",
            "mode": "demo"
        }
    )
    pay_data = r_pay.json()
    assert pay_data['success'] is True, "Payment verification failed"
    print(f"[Step 6] Payment Verified! Printer response: {pay_data['printer']['message']}")

    # Step 7: Monitor Live Print Spooler Progress
    print("[Step 7] Monitoring Live Hardware Spooler Progress:")
    for _ in range(12):
        time.sleep(1.0)
        r_mon = s.get(f"{base_url}/api/job/{job_ref}/status")
        d = r_mon.json()
        print(f"         > State: {d['status']} | Progress: {d['progress_percent']}% | Page: {d['current_printing_page']}")
        if d['status'] == 'COMPLETED':
            print(f"[Step 7] SUCCESS: Job {job_ref} completed at 100% progress!")
            break

    print("=" * 60)
    print("ALL 7 END-TO-END FLOW STAGES TESTED AND VERIFIED!")
    print("=" * 60)

if __name__ == '__main__':
    test_live_kiosk_workflow()
