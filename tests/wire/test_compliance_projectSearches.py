import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ForbiddenError, InternalServerError, ServiceUnavailableError, UnauthorizedError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_compliance_projectSearches_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "compliance.project_searches.create.0"
    client = get_client(test_id)
    client.compliance.project_searches.create()
    verify_request_count(test_id, "POST", "/compliance/v1/project-searches", None, 1)


def test_compliance_projectSearches_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.project_searches.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.project_searches.create()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/project-searches", None, 1)


def test_compliance_projectSearches_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "compliance.project_searches.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.compliance.project_searches.create()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/project-searches", None, 1)


def test_compliance_projectSearches_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "compliance.project_searches.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.compliance.project_searches.create()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/project-searches", None, 1)


def test_compliance_projectSearches_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.project_searches.create.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.project_searches.create()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/project-searches", None, 1)


def test_compliance_projectSearches_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.project_searches.create.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.project_searches.create()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/project-searches", None, 1)
