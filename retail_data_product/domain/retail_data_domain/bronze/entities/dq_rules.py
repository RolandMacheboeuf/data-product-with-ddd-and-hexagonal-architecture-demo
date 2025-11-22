from ....data_governance import DQCriticity, DQActionOnFail, FieldIsNotNullRule


class OrderIdNotNullRule(FieldIsNotNullRule):
    """
    Ensures that every order has a non-null unique identifier.
    """

    def __init__(self):
        super().__init__(
            dqr_id="order_id_not_null",
            criticity=DQCriticity.CRITICAL,
            action_on_fail=DQActionOnFail.ABORT_WORKFLOW,
            field_name="order_id",
        )


class PaymentIdNotNullRule(FieldIsNotNullRule):
    """
    Ensures that every payment has a non-null unique identifier.
    """

    def __init__(self):
        super().__init__(
            dqr_id="payment_id_not_null",
            criticity=DQCriticity.CRITICAL,
            action_on_fail=DQActionOnFail.ABORT_WORKFLOW,
            field_name="payment_id",
        )


class CampaignIdNotNullRule(FieldIsNotNullRule):
    """
    Ensures that every marketing campaign has a non-null unique identifier.
    """

    def __init__(self):
        super().__init__(
            dqr_id="campaign_id_not_null",
            criticity=DQCriticity.CRITICAL,
            action_on_fail=DQActionOnFail.ABORT_WORKFLOW,
            field_name="campaign_id",
        )
