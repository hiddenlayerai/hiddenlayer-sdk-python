import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, InternalServerError, NotFoundError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_integrations_assets_scans() -> None:
    """Test scans endpoint with WireMock"""
    test_id = "integrations.assets.scans.0"
    client = get_client(test_id)
    client.integrations.assets.scans(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "POST", "/integrations/v1/assets/asset_id/scans", None, 1)


def test_integrations_assets_scans_throws_bad_request_error() -> None:
    """Test scans endpoint error response (BadRequestError) with WireMock"""
    test_id = "integrations.assets.scans.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.integrations.assets.scans(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/integrations/v1/assets/asset_id/scans", None, 1)


def test_integrations_assets_scans_throws_not_found_error() -> None:
    """Test scans endpoint error response (NotFoundError) with WireMock"""
    test_id = "integrations.assets.scans.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.integrations.assets.scans(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/integrations/v1/assets/asset_id/scans", None, 1)


def test_integrations_assets_scans_throws_unprocessable_entity_error() -> None:
    """Test scans endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "integrations.assets.scans.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.integrations.assets.scans(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/integrations/v1/assets/asset_id/scans", None, 1)


def test_integrations_assets_scans_throws_internal_server_error() -> None:
    """Test scans endpoint error response (InternalServerError) with WireMock"""
    test_id = "integrations.assets.scans.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.integrations.assets.scans(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/integrations/v1/assets/asset_id/scans", None, 1)
