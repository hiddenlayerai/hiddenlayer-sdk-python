import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_detection_savedQueries_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "detection.saved_queries.list_.0"
    client = get_client(test_id)
    client.detection.saved_queries.list(
        sort="-created_at,+name",
    )
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", {"sort": "-created_at,+name"}, 1)


def test_detection_savedQueries_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "detection.saved_queries.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.detection.saved_queries.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.saved_queries.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.saved_queries.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.saved_queries.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.saved_queries.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "detection.saved_queries.list_.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.detection.saved_queries.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.saved_queries.list_.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.saved_queries.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "detection.saved_queries.list_.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.detection.saved_queries.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "detection.saved_queries.create.0"
    client = get_client(test_id)
    client.detection.saved_queries.create(
        name="name",
        query="query",
        scope="tenant",
    )
    verify_request_count(test_id, "POST", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "detection.saved_queries.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.detection.saved_queries.create(
            name="x",
            query="x",
            scope="tenant",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.saved_queries.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.saved_queries.create(
            name="x",
            query="x",
            scope="tenant",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.saved_queries.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.saved_queries.create(
            name="x",
            query="x",
            scope="tenant",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.saved_queries.create.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.saved_queries.create(
            name="x",
            query="x",
            scope="tenant",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "detection.saved_queries.create.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.detection.saved_queries.create(
            name="x",
            query="x",
            scope="tenant",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/saved-queries", None, 1)


def test_detection_savedQueries_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "detection.saved_queries.get.0"
    client = get_client(test_id)
    client.detection.saved_queries.get(
        saved_query_id="saved_query_id",
    )
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "detection.saved_queries.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.detection.saved_queries.get(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.saved_queries.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.saved_queries.get(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.saved_queries.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.saved_queries.get(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "detection.saved_queries.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.detection.saved_queries.get(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.saved_queries.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.saved_queries.get(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "detection.saved_queries.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.detection.saved_queries.get(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "detection.saved_queries.update.0"
    client = get_client(test_id)
    client.detection.saved_queries.update(
        saved_query_id="saved_query_id",
    )
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "detection.saved_queries.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.detection.saved_queries.update(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.saved_queries.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.saved_queries.update(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.saved_queries.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.saved_queries.update(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "detection.saved_queries.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.detection.saved_queries.update(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.saved_queries.update.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.saved_queries.update(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "detection.saved_queries.update.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.detection.saved_queries.update(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "detection.saved_queries.delete.0"
    client = get_client(test_id)
    client.detection.saved_queries.delete(
        saved_query_id="saved_query_id",
    )
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "detection.saved_queries.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.detection.saved_queries.delete(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.saved_queries.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.saved_queries.delete(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.saved_queries.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.saved_queries.delete(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "detection.saved_queries.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.detection.saved_queries.delete(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.saved_queries.delete.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.saved_queries.delete(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)


def test_detection_savedQueries_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "detection.saved_queries.delete.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.detection.saved_queries.delete(
            saved_query_id="saved_query_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/detection/v2/saved-queries/saved_query_id", None, 1)
