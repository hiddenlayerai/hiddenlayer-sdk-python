import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import NotFoundError, ServiceUnavailableError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_models_versions_locations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "models.versions.locations.get.0"
    client = get_client(test_id)
    client.models.versions.locations.get(
        version_id="version_id",
        key="key",
    )
    verify_request_count(test_id, "GET", "/api/v2/models/versions/version_id/locations/key", None, 1)


def test_models_versions_locations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.versions.locations.get.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.versions.locations.get(
            version_id="version_id",
            key="key",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/models/versions/version_id/locations/key", None, 1)


def test_models_versions_locations_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "models.versions.locations.update.0"
    client = get_client(test_id)
    client.models.versions.locations.update(
        version_id="version_id",
        key="key",
        request="string",
    )
    verify_request_count(test_id, "PUT", "/api/v2/models/versions/version_id/locations/key", None, 1)


def test_models_versions_locations_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.versions.locations.update.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.versions.locations.update(
            version_id="version_id",
            key="key",
            request="string",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/models/versions/version_id/locations/key", None, 1)


def test_models_versions_locations_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "models.versions.locations.update.2"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.models.versions.locations.update(
            version_id="version_id",
            key="key",
            request="string",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/models/versions/version_id/locations/key", None, 1)
