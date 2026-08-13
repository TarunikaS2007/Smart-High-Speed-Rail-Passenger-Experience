import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "passenger_data.csv"


def load_passenger_data():
    """Load passenger analytics data from the CSV file."""
    passengers = []

    if not DATA_FILE.exists():
        return passengers

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            passengers.append(
                {
                    "route": row.get("route", "Unknown"),
                    "passenger_count": int(row.get("passenger_count", 0)),
                    "avg_ticket_price": float(row.get("avg_ticket_price", 0)),
                    "wait_time_minutes": float(row.get("wait_time_minutes", 0)),
                    "on_time_rate": row.get("on_time_rate", "No"),
                    "satisfaction_score": float(row.get("satisfaction_score", 0)),
                    "service_rating": row.get("service_rating", "Average"),
                }
            )

    return passengers
