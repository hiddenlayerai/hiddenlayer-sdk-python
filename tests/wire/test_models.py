import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ConflictError, NotFoundError, SensorSorModel, ServiceUnavailableError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_models_retrieve() -> None:
    """Test retrieve endpoint with WireMock"""
    test_id = "models.retrieve.0"
    client = get_client(test_id)
    client.models.retrieve(
        model_id="model_id",
    )
    verify_request_count(test_id, "GET", "/api/v2/models/model_id", None, 1)


def test_models_retrieve_throws_bad_request_error() -> None:
    """Test retrieve endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.retrieve.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.retrieve(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/models/model_id", None, 1)


def test_models_retrieve_throws_not_found_error() -> None:
    """Test retrieve endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.retrieve.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.retrieve(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/models/model_id", None, 1)


def test_models_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "models.delete.0"
    client = get_client(test_id)
    client.models.delete(
        model_id="model_id",
    )
    verify_request_count(test_id, "DELETE", "/api/v2/models/model_id", None, 1)


def test_models_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.delete(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/models/model_id", None, 1)


def test_models_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.delete.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.delete(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/models/model_id", None, 1)


def test_models_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "models.delete.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.models.delete(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/models/model_id", None, 1)


def test_models_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "models.delete.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.models.delete(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/models/model_id", None, 1)


def test_models_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "models.list_.0"
    client = get_client(test_id)
    client.models.list()
    verify_request_count(test_id, "GET", "/api/v2/models", None, 1)


def test_models_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/models", None, 1)


def test_models_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.list_.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/models", None, 1)


def test_models_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "models.update.0"
    client = get_client(test_id)
    client.models.update(
        request=[
            SensorSorModel(
                name="loan application",
                source="azure",
            )
        ],
    )
    verify_request_count(test_id, "PUT", "/api/v2/models", None, 1)


def test_models_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.update(
            request=[
                SensorSorModel(
                    name="name",
                    source="source",
                ),
                SensorSorModel(
                    name="name",
                    source="source",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/models", None, 1)


def test_models_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "models.update.2"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.models.update(
            request=[
                SensorSorModel(
                    name="name",
                    source="source",
                ),
                SensorSorModel(
                    name="name",
                    source="source",
                ),
            ],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/models", None, 1)
