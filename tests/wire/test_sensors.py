import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ConflictError, NotFoundError, ServiceUnavailableError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_sensors_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "sensors.create.0"
    client = get_client(test_id)
    client.sensors.create(
        plaintext_name="plaintext_name",
    )
    verify_request_count(test_id, "POST", "/api/v2/sensors/create", None, 1)


def test_sensors_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "sensors.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sensors.create(
            plaintext_name="plaintext_name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sensors/create", None, 1)


def test_sensors_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "sensors.create.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.sensors.create(
            plaintext_name="plaintext_name",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sensors/create", None, 1)


def test_sensors_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "sensors.create.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.sensors.create(
            plaintext_name="plaintext_name",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sensors/create", None, 1)


def test_sensors_retrieve() -> None:
    """Test retrieve endpoint with WireMock"""
    test_id = "sensors.retrieve.0"
    client = get_client(test_id)
    client.sensors.retrieve(
        sensor_id="sensor_id",
    )
    verify_request_count(test_id, "GET", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_retrieve_throws_bad_request_error() -> None:
    """Test retrieve endpoint error response (BadRequestError) with WireMock"""
    test_id = "sensors.retrieve.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sensors.retrieve(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_retrieve_throws_not_found_error() -> None:
    """Test retrieve endpoint error response (NotFoundError) with WireMock"""
    test_id = "sensors.retrieve.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sensors.retrieve(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "sensors.update.0"
    client = get_client(test_id)
    client.sensors.update(
        sensor_id="sensor_id",
    )
    verify_request_count(test_id, "PUT", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "sensors.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sensors.update(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "sensors.update.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sensors.update(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "sensors.update.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.sensors.update(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "sensors.delete.0"
    client = get_client(test_id)
    client.sensors.delete(
        sensor_id="sensor_id",
    )
    verify_request_count(test_id, "DELETE", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "sensors.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sensors.delete(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "sensors.delete.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sensors.delete(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "sensors.delete.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.sensors.delete(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "sensors.delete.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.sensors.delete(
            sensor_id="sensor_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/sensors/sensor_id", None, 1)


def test_sensors_query_legacy() -> None:
    """Test query_legacy endpoint with WireMock"""
    test_id = "sensors.query_legacy.0"
    client = get_client(test_id)
    client.sensors.query_legacy()
    verify_request_count(test_id, "POST", "/api/v2/sensors", None, 1)


def test_sensors_query_legacy_throws_bad_request_error() -> None:
    """Test query_legacy endpoint error response (BadRequestError) with WireMock"""
    test_id = "sensors.query_legacy.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sensors.query_legacy()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sensors", None, 1)


def test_sensors_query() -> None:
    """Test query endpoint with WireMock"""
    test_id = "sensors.query.0"
    client = get_client(test_id)
    client.sensors.query()
    verify_request_count(test_id, "POST", "/api/v2/sensors/query", None, 1)


def test_sensors_query_throws_bad_request_error() -> None:
    """Test query endpoint error response (BadRequestError) with WireMock"""
    test_id = "sensors.query.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sensors.query()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sensors/query", None, 1)
