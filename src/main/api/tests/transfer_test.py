import pytest


@pytest.mark.api_kislukhin
class TestTransfer:


    def test_transfer_valid(self, api_manager, create_user2_request, prep_to_transfer):
        response = api_manager.user_steps.transfer(create_user2_request, prep_to_transfer)
        assert response.fromAccountIdBalance == 100


    def test_transfer_invalid_insufficient_funds(self, api_manager, create_user2_request, prep_to_transfer):
        prep_to_transfer.amount = 2000
        api_manager.user_steps.transfer_invalid(create_user2_request, prep_to_transfer)

