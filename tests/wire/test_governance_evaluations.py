import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    InternalServerError,
    NotFoundError,
    ServiceUnavailableError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_evaluations_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "governance.evaluations.list_.0"
    client = get_client(test_id)
    client.governance.evaluations.list(
        artifact_ids=["artifact_ids"],
    )
    verify_request_count(test_id, "GET", "/governance/v1/evaluations", {"artifact_ids": "artifact_ids"}, 1)


def test_governance_evaluations_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.evaluations.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.evaluations.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations", None, 1)


def test_governance_evaluations_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.evaluations.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.evaluations.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations", None, 1)


def test_governance_evaluations_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.evaluations.list_.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.evaluations.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations", None, 1)


def test_governance_evaluations_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.evaluations.list_.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.evaluations.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations", None, 1)


def test_governance_evaluations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "governance.evaluations.get.0"
    client = get_client(test_id)
    client.governance.evaluations.get(
        artifact_id="artifact_id",
    )
    verify_request_count(test_id, "GET", "/governance/v1/evaluations/artifact_id", None, 1)


def test_governance_evaluations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.evaluations.get.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.evaluations.get(
            artifact_id="artifact_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations/artifact_id", None, 1)


def test_governance_evaluations_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.evaluations.get.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.evaluations.get(
            artifact_id="artifact_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations/artifact_id", None, 1)


def test_governance_evaluations_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.evaluations.get.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.evaluations.get(
            artifact_id="artifact_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations/artifact_id", None, 1)


def test_governance_evaluations_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.evaluations.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.evaluations.get(
            artifact_id="artifact_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/evaluations/artifact_id", None, 1)
