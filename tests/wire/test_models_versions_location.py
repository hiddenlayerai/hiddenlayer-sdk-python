import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import NotFoundError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_models_versions_location_internal() -> None:
    """Test internal endpoint with WireMock"""
    test_id = "models.versions.location.internal.0"
    client = get_client(test_id)
    client.models.versions.location.internal(
        version_id="version_id",
    )
    verify_request_count(test_id, "GET", "/api/v2/models/versions/version_id/location/internal", None, 1)


def test_models_versions_location_internal_throws_not_found_error() -> None:
    """Test internal endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.versions.location.internal.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.versions.location.internal(
            version_id="version_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/models/versions/version_id/location/internal", None, 1)
