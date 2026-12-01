import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, InternalServerError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_eulaResponses_self_() -> None:
    """Test self endpoint with WireMock"""
    test_id = "eula_responses.self_.0"
    client = get_client(test_id)
    client.eula_responses.self_()
    verify_request_count(test_id, "GET", "/api/v2/eula-responses/self", None, 1)


def test_eulaResponses_self__throws_bad_request_error() -> None:
    """Test self endpoint error response (BadRequestError) with WireMock"""
    test_id = "eula_responses.self_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.eula_responses.self_()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/eula-responses/self", None, 1)


def test_eulaResponses_self__throws_internal_server_error() -> None:
    """Test self endpoint error response (InternalServerError) with WireMock"""
    test_id = "eula_responses.self_.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.eula_responses.self_()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/eula-responses/self", None, 1)
