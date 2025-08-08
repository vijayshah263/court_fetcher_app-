from fetcher import fetch_case_data

# Example: Delhi High Court case input
case_type = "W.P.(C)"
case_number = "1234"
filing_year = "2023"

data = fetch_case_data(case_type, case_number, filing_year)

if data:
    print("✅ Data fetched successfully")
    print(data)
else:
    print("❌ No data fetched. Court site may be down or input wrong.")
