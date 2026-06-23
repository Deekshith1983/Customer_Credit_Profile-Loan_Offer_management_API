from models.credit_gap import CreditGap

from repositories.customer_repository import CustomerRepository
from repositories.credit_gap_repository import CreditGapRepository

from validators.validators import Validator

from utils.constants import (
    OPEN,
    RESOLVED
)

from utils.helpers import utc_now

from utils.exceptions import (
    NotFoundException,
    BusinessException
)


class CreditGapService:

    @staticmethod
    def create_credit_gap(customer_id, data):

        Validator.validate_id(customer_id)

        Validator.required(
            data,
            [
                "factor",
                "current_value",
                "ideal_value",
                "impact",
                "estimated_score_gain",
                "action_description"
            ]
        )

        Validator.validate_impact(data["impact"])

        customer = CustomerRepository.get_by_id(customer_id)

        if not customer:
            raise NotFoundException(
                "Customer not found."
            )

        gap = CreditGap(
            customer_id=customer_id,
            factor=data["factor"],
            current_value=data["current_value"],
            ideal_value=data["ideal_value"],
            impact=data["impact"],
            estimated_score_gain=data["estimated_score_gain"],
            action_description=data["action_description"],
            status=OPEN
        )

        gap = CreditGapRepository.create(gap)

        return gap.to_dict()

    @staticmethod
    def resolve_credit_gap(gap_id):

        Validator.validate_id(gap_id)

        gap = CreditGapRepository.get_by_id(gap_id)

        if not gap:
            raise NotFoundException(
                "Credit gap not found."
            )

        if gap.status == RESOLVED:
            raise BusinessException(
                "Credit gap is already resolved."
            )

        gap.status = RESOLVED
        gap.resolved_at = utc_now()

        CreditGapRepository.update()

        return gap.to_dict()