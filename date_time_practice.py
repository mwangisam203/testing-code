"""Topic 34: dates, times, and timedeltas."""


from datetime import date, datetime, timedelta


today = date.today()
next_week = today + timedelta(days=7)

print(f"Today: {today}")
print(f"Next week: {next_week}")


deadline = datetime(2026, 7, 15, 17, 0)
now = datetime.now()
time_left = deadline - now

# Date/time thinking:
# `date` is for calendar days.
# `datetime` is for calendar day + clock time.
# `timedelta` is a duration, like 7 days or 3 hours.
print(f"Deadline: {deadline}")
print(f"Days left: {time_left.days}")


def is_overdue(due_date: date) -> bool:
    return date.today() > due_date


print(f"Is yesterday overdue? {is_overdue(today - timedelta(days=1))}")


# Tip: `strftime` formats dates for people.
friendly_today = today.strftime("%B %d, %Y")
print(f"Friendly date: {friendly_today}")

# Dates are useful for deadlines, logs, reports, reminders, and filtering data.

tomorrow = today + timedelta(days=1)
print(f"Tomorrow: {tomorrow.isoformat()}")

weekday_name = today.strftime("%A")
print(f"Today is {weekday_name}.")

days_until_deadline = (deadline - today).days
print(f"Days until deadline: {days_until_deadline}")

def days_until(due_date: date, from_date: date) -> int:
    return (due_date - from_date).days

print(f"Days until deadline: {days_until(deadline.date(), today)}")

def is_due_today(due_date: date) -> bool:
    return due_date == date.today()

print(f"Is today the deadline? {is_due_today(today)}")

print(f"Days in next week interval: {(next_week - today).days}")

from datetime import date
start_date = date(2026, 1, 1)
end_date = date(2026, 1, 8)
print((end_date - start_date).days)

from datetime import date
meeting_day = date(2026, 12, 25)
print(f'Meeting weekday: {meeting_day.strftime("%A")}')

from datetime import timedelta
due_date = date(2026, 12, 25) + timedelta(days=3)
print(f'Due date after three days: {due_date}')

print(f'ISO date: {meeting_day.isoformat()}')
