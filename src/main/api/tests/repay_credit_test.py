import pytest


@pytest.mark.api_kislukhin
class TestRepayCredit:


    def test_repay_credit_valid(self, api_manager, create_credit_allow_user, prep_to_credit_repay):
        response = api_manager.user_steps.repay_credit(create_credit_allow_user, prep_to_credit_repay)
        assert response.amountDeposited == 7000


    def test_repay_credit_invalid_amount(self, api_manager, create_credit_allow_user, prep_to_credit_repay):
        prep_to_credit_repay.amount = 2000
        api_manager.user_steps.repay_credit_invalid_amount(create_credit_allow_user, prep_to_credit_repay)
