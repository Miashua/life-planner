import json
from datetime import datetime, timedelta
from pathlib import Path
from icalendar import Calendar, Event
import pytz


BASE = Path(__file__).resolve().parent.parent

DATA_FILE = BASE / "data" / "schedule.json"
OUTPUT_FILE = BASE / "calendar" / "calendar.ics"


def create_calendar():
    cal = Calendar()

    cal.add("prodid", "-//Joel Life Planner//")
    cal.add("version", "2.0")

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    timezone = pytz.timezone(data["timezone"])

    events = data["events"]

    start_date = datetime(2026, 7, 13)
    end_date = datetime(2026, 12, 31)

    current = start_date

    while current <= end_date:

        day_code = current.strftime("%a").upper()[:2]

        for item in events:

            if item.get("type") == "daily" or day_code in item.get("days", []):

                event = Event()

                event.add("summary", item["title"])

                start_time = datetime.strptime(
                    item["start"], "%H:%M"
                ).time()

                end_time = datetime.strptime(
                    item["end"], "%H:%M"
                ).time()

                start = timezone.localize(
                    datetime.combine(current.date(), start_time)
                )

                end = timezone.localize(
                    datetime.combine(current.date(), end_time)
                )

                event.add("dtstart", start)
                event.add("dtend", end)

                cal.add_component(event)

        current += timedelta(days=1)

    with open(OUTPUT_FILE, "wb") as file:
        file.write(cal.to_ical())

    print("Created:", OUTPUT_FILE)


if __name__ == "__main__":
    create_calendar()