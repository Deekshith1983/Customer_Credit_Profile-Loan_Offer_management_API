from sqlalchemy.exc import IntegrityError

from models.customer import Customer

from repositories.customer_repository import CustomerRepository
from repositories.credit_gap_repository import CreditGapRepository

from validators.validators import Validator

from utils.helpers import utc_now
from utils.exceptions import (
    ConflictException,
    NotFoundException
)


class CustomerService:

    @staticmethod
    def create_customer(data):
        Validator.required(
            data,
            ["name", "mobile", "pan"]
        )

        Validator.validate_mobile(data["mobile"])
        Validator.validate_pan(data["pan"])

        existing = CustomerRepository.get_by_mobile(
            data["mobile"]
        )

        if existing:
            raise ConflictException(
                "Mobile already exists."
            )

        customer = Customer(
            name=data["name"],
            mobile=data["mobile"],
            pan=data["pan"]
        )

        try:
            customer = CustomerRepository.create(customer)
            return customer.to_dict()

        except IntegrityError:
            raise ConflictException(
                "Mobile already exists."
            )

    @staticmethod
    def update_credit_score(customer_id, score):
        Validator.validate_id(customer_id)
        Validator.validate_score(score)

        customer = CustomerRepository.get_by_id(
            customer_id
        )

        if not customer:
            raise NotFoundException(
                "Customer not found."
            )

        customer.cibil_score = score
        customer.score_fetched_at = utc_now()

        CustomerRepository.update()

        return customer.to_dict()

    @staticmethod
    def get_credit_profile(customer_id):
        Validator.validate_id(customer_id)

        customer = CustomerRepository.get_by_id(
            customer_id
        )

        if not customer:
            raise NotFoundException(
                "Customer not found."
            )

        gaps = CreditGapRepository.get_by_customer(
            customer_id
        )

        open_gaps = [
            gap for gap in gaps
            if gap.status == "open"
        ]

        resolved_gaps = [
            gap for gap in gaps
            if gap.status == "resolved"
        ]

        current_score = customer.cibil_score or 0

        potential_score = (
            current_score +
            sum(
                gap.estimated_score_gain
                for gap in open_gaps
            )
        )

        return {
            "customer": customer.to_dict(),
            "current_score": customer.cibil_score,
            "score_fetched_at": (
                customer.score_fetched_at.isoformat()
                if customer.score_fetched_at
                else None
            ),
            "potential_score": potential_score,
            "credit_gaps": [
                gap.to_dict()
                for gap in gaps
            ],
            "open_gaps": [
                gap.to_dict()
                for gap in open_gaps
            ],
            "resolved_gaps": [
                gap.to_dict()
                for gap in resolved_gaps
            ]
        }

    @staticmethod
    def improvement_summary(customer_id):
        Validator.validate_id(customer_id)

        customer = CustomerRepository.get_by_id(
            customer_id
        )

        if not customer:
            raise NotFoundException(
                "Customer not found."
            )

        resolved = CreditGapRepository.get_resolved(
            customer_id
        )

        open_gaps = CreditGapRepository.get_open(
            customer_id
        )

        recovered_score = sum(
            gap.estimated_score_gain
            for gap in resolved
        )

        remaining_score_gain = sum(
            gap.estimated_score_gain
            for gap in open_gaps
        )

        return {
            "resolved_gaps": len(resolved),
            "recovered_score": recovered_score,
            "remaining_score_gain": remaining_score_gain
        }