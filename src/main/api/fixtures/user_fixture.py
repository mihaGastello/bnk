import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest, CreateCreditUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.request_credit_request import RequestCreditRequest
from src.main.api.models.transfer_request import TransferRequest
# from src.main.api.generators.model_generator import RandomModelGenerator


@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def create_user2_request(api_manager):
    user2_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user2_request)
    return user2_request


@pytest.fixture
def create_account(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)
    return response.id


@pytest.fixture
def create_credit_allow_user(api_manager):
    user_request = RandomModelGenerator.generate(CreateCreditUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def prep_to_transfer(api_manager, create_user2_request, create_user_request) -> TransferRequest:
    response1 = api_manager.user_steps.create_account(create_user_request)
    response2 = api_manager.user_steps.create_account(create_user2_request)
    deposit_account_request = DepositAccountRequest(accountId=response2.id, amount=1500)
    api_manager.user_steps.deposit_account(create_user2_request, deposit_account_request)
    return TransferRequest(fromAccountId=response2.id, toAccountId=response1.id, amount=1400)


@pytest.fixture
def prep_to_deposit(api_manager, create_user_request) -> DepositAccountRequest:
    response = api_manager.user_steps.create_account(create_user_request)
    return DepositAccountRequest(accountId=response.id, amount=1100)


@pytest.fixture
def prep_to_credit_request(api_manager, create_credit_allow_user) -> RequestCreditRequest:
    response = api_manager.user_steps.create_account(create_credit_allow_user)
    return RequestCreditRequest(accountId=response.id, amount=7000, termMonths=12)


@pytest.fixture
def prep_to_credit_repay(api_manager, create_credit_allow_user) -> RepayCreditRequest:
    response = api_manager.user_steps.create_account(create_credit_allow_user)
    request_credit_request = RequestCreditRequest(accountId=response.id, amount=7000, termMonths=12)
    response2 = api_manager.user_steps.request_credit(create_credit_allow_user, request_credit_request)
    return RepayCreditRequest(creditId= response2.creditId, accountId=response.id, amount=7000)
