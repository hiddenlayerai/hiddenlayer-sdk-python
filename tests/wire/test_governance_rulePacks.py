import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ForbiddenError, InternalServerError, ServiceUnavailableError, UnauthorizedError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_rulePacks_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "governance.rule_packs.list_.0"
    client = get_client(test_id)
    client.governance.rule_packs.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/governance/v2/rule-packs", {"limit": "50"}, 1)


def test_governance_rulePacks_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.rule_packs.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.rule_packs.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/rule-packs", None, 1)


def test_governance_rulePacks_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.rule_packs.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.rule_packs.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/rule-packs", None, 1)


def test_governance_rulePacks_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.rule_packs.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.rule_packs.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/rule-packs", None, 1)


def test_governance_rulePacks_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_packs.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_packs.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/rule-packs", None, 1)


def test_governance_rulePacks_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_packs.list_.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_packs.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/rule-packs", None, 1)
