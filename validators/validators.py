import re

from utils.constants import (
    VALID_IMPACTS,
    VALID_GAP_STATUS,
    VALID_OFFER_STATUS,
)
from utils.exceptions import ValidationException

PAN_REGEX = r"^[A-Z]{5}[0-9]{4}[A-Z]$"


class Validator:

    @staticmethod
    def required(data, fields):
        """
        Validate required fields.
        """
        missing = []

        for field in fields:
            if field not in data or data[field] in [None, ""]:
                missing.append(field)

        if missing:
            raise ValidationException(
                f"Missing required field(s): {', '.join(missing)}"
            )

    @staticmethod
    def validate_id(value, field_name="id"):

        if not isinstance(value, int):
            raise ValidationException(
                f"{field_name} must be an integer."
            )

        if value <= 0:
            raise ValidationException(
                f"{field_name} must be greater than zero."
            )

    @staticmethod
    def validate_mobile(mobile):

        if not isinstance(mobile, str):
            raise ValidationException(
                "Mobile number must be a string."
            )

        if not mobile.isdigit():
            raise ValidationException(
                "Mobile number must contain digits only."
            )

        if len(mobile) != 10:
            raise ValidationException(
                "Mobile number must contain exactly 10 digits."
            )

    @staticmethod
    def validate_pan(pan):

        if not isinstance(pan, str):
            raise ValidationException(
                "PAN must be a string."
            )

        if not re.match(PAN_REGEX, pan):
            raise ValidationException(
                "Invalid PAN format."
            )

    @staticmethod
    def validate_score(score):

        if not isinstance(score, int):
            raise ValidationException(
                "Score must be an integer."
            )

        if score < 300 or score > 900:
            raise ValidationException(
                "Score must be between 300 and 900."
            )

    @staticmethod
    def validate_amount(amount):

        if not isinstance(amount, (int, float)):
            raise ValidationException(
                "Amount must be numeric."
            )

        if amount <= 0:
            raise ValidationException(
                "Amount must be greater than zero."
            )

    @staticmethod
    def validate_interest_rate(rate):

        if not isinstance(rate, (int, float)):
            raise ValidationException(
                "Interest rate must be numeric."
            )

        if rate <= 0:
            raise ValidationException(
                "Interest rate must be greater than zero."
            )

        if rate > 100:
            raise ValidationException(
                "Interest rate cannot exceed 100%."
            )

    @staticmethod
    def validate_tenure(months):

        if not isinstance(months, int):
            raise ValidationException(
                "Tenure must be an integer."
            )

        if months <= 0:
            raise ValidationException(
                "Tenure must be greater than zero."
            )

    @staticmethod
    def validate_impact(impact):

        if impact not in VALID_IMPACTS:
            raise ValidationException(
                f"Impact must be one of {sorted(VALID_IMPACTS)}."
            )

    @staticmethod
    def validate_gap_status(status):

        if status not in VALID_GAP_STATUS:
            raise ValidationException(
                f"Gap status must be one of {sorted(VALID_GAP_STATUS)}."
            )

    @staticmethod
    def validate_offer_status(status):

        if status not in VALID_OFFER_STATUS:
            raise ValidationException(
                f"Offer status must be one of {sorted(VALID_OFFER_STATUS)}."
            )
        
"""
Instead of creating dozens of standalone functions, we encapsulate them in a Validator class with @staticmethods.
Advantages:
Clear namespace (Validator.validate_pan(...))
Easy reuse across services
Easy to extend
Easier unit testing
No object instantiation required
"""