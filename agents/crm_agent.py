import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime, timedelta

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive"
]

credentials = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials/service_account.json",
    scope
)

client = gspread.authorize(credentials)

sheet = client.open("AI Growth CRM").sheet1


def save_company(company_info, score, email):

    today = datetime.today().strftime("%d %b %Y")
    follow_up = (datetime.today() + timedelta(days=7)).strftime("%d %b %Y")

    row = [
        company_info["company"],
        company_info["industry"],
        company_info["website"],
        score,
        today,
        follow_up,
        "Waiting",
        email
    ]

    sheet.append_row(row)

    print("Saved to CRM!")