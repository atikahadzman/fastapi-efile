from datetime import date, datetime

def DateFormat(value):
    if value is None:
        return None

    if isinstance(value, (date, datetime)):
        return value.strftime("%d %B %Y")

    return None