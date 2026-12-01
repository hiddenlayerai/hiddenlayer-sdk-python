import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import InternalServerError, ServiceUnavailableError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_licenses_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "governance.licenses.list_.0"
    client = get_client(test_id)
    client.governance.licenses.list()
    verify_request_count(test_id, "GET", "/governance/v1/licenses", None, 1)


def test_governance_licenses_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.licenses.list_.1"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.licenses.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/licenses", None, 1)


def test_governance_licenses_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.licenses.list_.2"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.licenses.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/licenses", None, 1)
