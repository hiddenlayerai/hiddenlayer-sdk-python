import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    PreconditionFailedError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_compliance_projects_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "compliance.projects.list_.0"
    client = get_client(test_id)
    client.compliance.projects.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/compliance/v1/projects", {"limit": "50"}, 1)


def test_compliance_projects_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.projects.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.projects.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects", None, 1)


def test_compliance_projects_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "compliance.projects.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.compliance.projects.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects", None, 1)


def test_compliance_projects_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "compliance.projects.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.compliance.projects.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects", None, 1)


def test_compliance_projects_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "compliance.projects.list_.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.compliance.projects.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects", None, 1)


def test_compliance_projects_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.projects.list_.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.projects.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects", None, 1)


def test_compliance_projects_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.projects.list_.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.projects.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "compliance.projects.create.0"
    client = get_client(test_id)
    client.compliance.projects.create()
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.projects.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "compliance.projects.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "compliance.projects.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "compliance.projects.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "compliance.projects.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.projects.create.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.projects.create.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.projects.create()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/projects", None, 1)


def test_compliance_projects_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "compliance.projects.get.0"
    client = get_client(test_id)
    client.compliance.projects.get(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/compliance/v1/projects/00000000-0000-0000-0000-000000000000", None, 1)


def test_compliance_projects_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.projects.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.projects.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "compliance.projects.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.compliance.projects.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "compliance.projects.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.compliance.projects.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "compliance.projects.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.compliance.projects.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.projects.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.projects.get(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.projects.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.projects.get(
            id="id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "compliance.projects.update.0"
    client = get_client(test_id)
    client.compliance.projects.update(
        id="00000000-0000-0000-0000-000000000000",
        if_unmodified_since="Sat, 29 Oct 1994 19:43:31 GMT",
    )
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/00000000-0000-0000-0000-000000000000", None, 1)


def test_compliance_projects_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.projects.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "compliance.projects.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "compliance.projects.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "compliance.projects.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "compliance.projects.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_precondition_failed_error() -> None:
    """Test update endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "compliance.projects.update.6"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "compliance.projects.update.7"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.projects.update.8"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.projects.update.9"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.projects.update(
            id="id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "compliance.projects.delete.0"
    client = get_client(test_id)
    client.compliance.projects.delete(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/00000000-0000-0000-0000-000000000000", None, 1)


def test_compliance_projects_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.projects.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.projects.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "compliance.projects.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.compliance.projects.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "compliance.projects.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.compliance.projects.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "compliance.projects.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.compliance.projects.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.projects.delete.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.projects.delete(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/id", None, 1)


def test_compliance_projects_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.projects.delete.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.projects.delete(
            id="id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/projects/id", None, 1)
