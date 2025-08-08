import requests
from bs4 import BeautifulSoup

def fetch_case_data(case_type, case_number, filing_year):
    try:
        url = "https://districts.ecourts.gov.in/india/haryana/faridabad/case-status"
        session = requests.Session()

        # Step 1: Get initial search page to extract cookies and headers
        res = session.get(url, timeout=10)
        soup = BeautifulSoup(res.text, 'html.parser')

        # Step 2: Find form action (hidden token is often needed)
        form = soup.find("form", {"id": "ecourts_case_status"})
        if not form:
            print("❌ Could not find search form.")
            return None

        action_url = form.get("action")
        full_post_url = "https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/index"

        payload = {
            "state_cd": "HR",  # Haryana
            "dist_cd": "HRFAR",  # Faridabad code
            "court_code": "0",  # Default
            "case_type": case_type.strip(),
            "case_no": case_number.strip(),
            "case_year": filing_year.strip(),
            "submit": "Search"
        }

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Referer": url
        }

        # Step 3: Send POST request to actual case search
        response = session.post(full_post_url, data=payload, headers=headers, timeout=15)

        if response.status_code != 200:
            print("❌ Error: Status Code", response.status_code)
            return None

        soup = BeautifulSoup(response.text, "html.parser")
        table = soup.find("table", {"class": "table table-bordered"})

        if not table:
            print("❌ Table not found in response.")
            return None

        case_data = {}
        for row in table.find_all("tr"):
            cols = row.find_all("td")
            if len(cols) == 2:
                key = cols[0].get_text(strip=True)
                val = cols[1].get_text(strip=True)
                case_data[key] = val

        return case_data if case_data else None

    except Exception as e:
        print("⚠️ Error fetching case:", e)
        return None
