import pytest


@pytest.mark.api_kislukhin
class TestDepositAccount:


    def test_deposit_account(self, api_manager, create_user_request, prep_to_deposit):
        response = api_manager.user_steps.deposit_account(create_user_request, prep_to_deposit)
        assert response.balance == 1100

