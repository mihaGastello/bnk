import pytest


@pytest.mark.api_kislukhin
class TestRequestCredit:


    def test_request_credit_valid(self, api_manager, create_credit_allow_user, prep_to_credit_request):
        response = api_manager.user_steps.request_credit(create_credit_allow_user, prep_to_credit_request)
        assert response.balance == 7000


    def test_request_credit_invalid_role_permission(self, api_manager, create_user_request, prep_to_credit_request):
        api_manager.user_steps.request_credit_invalid_role(create_user_request, prep_to_credit_request)


    @pytest.mark.parametrize(
        "amount",
        [0, 1000, 4999, 15001, 50000, 1000000]
    )

    def test_request_credit_invalid_amount(self, api_manager, create_credit_allow_user, prep_to_credit_request, amount):
        prep_to_credit_request.amount = amount
        api_manager.user_steps.request_credit_invalid_amount(create_credit_allow_user, prep_to_credit_request)
