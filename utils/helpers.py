from datetime import datetime


def utc_now():
    return datetime.utcnow()


def serialize_datetime(value):
    if value is None:
        return None

    return value.isoformat()