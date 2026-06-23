OPEN = "open"
RESOLVED = "resolved"

PENDING = "pending"
ACTIVE = "active"
DISBURSED = "disbursed"

HIGH = "high"
MEDIUM = "medium"
LOW = "low"

VALID_IMPACTS = {
    HIGH,
    MEDIUM,
    LOW,
}

VALID_GAP_STATUS = {
    OPEN,
    RESOLVED,
}

VALID_OFFER_STATUS = {
    PENDING,
    ACTIVE,
    DISBURSED,
}

ALLOWED_STATUS_TRANSITIONS = {
    PENDING: {ACTIVE},
    ACTIVE: {DISBURSED},
    DISBURSED: set(),
}