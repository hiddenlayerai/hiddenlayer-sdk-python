import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, NotFoundError, ServiceUnavailableError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_mitre_atlas_techniques_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "mitre.atlas.techniques.get.0"
    client = get_client(test_id)
    client.mitre.atlas.techniques.get(
        technique_id="AML.T0043",
    )
    verify_request_count(test_id, "GET", "/mitre/v1/atlas/techniques/AML.T0043", None, 1)


def test_mitre_atlas_techniques_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "mitre.atlas.techniques.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.mitre.atlas.techniques.get(
            technique_id="technique_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/mitre/v1/atlas/techniques/technique_id", None, 1)


def test_mitre_atlas_techniques_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "mitre.atlas.techniques.get.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.mitre.atlas.techniques.get(
            technique_id="technique_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/mitre/v1/atlas/techniques/technique_id", None, 1)


def test_mitre_atlas_techniques_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "mitre.atlas.techniques.get.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.mitre.atlas.techniques.get(
            technique_id="technique_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/mitre/v1/atlas/techniques/technique_id", None, 1)
