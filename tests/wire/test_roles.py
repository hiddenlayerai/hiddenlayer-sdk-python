import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import InternalServerError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_roles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "roles.list_.0"
    client = get_client(test_id)
    client.roles.list()
    verify_request_count(test_id, "GET", "/api/v2/roles", None, 1)


def test_roles_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "roles.list_.1"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.roles.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/roles", None, 1)
