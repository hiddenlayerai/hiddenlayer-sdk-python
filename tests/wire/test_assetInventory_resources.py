import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, InternalServerError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_resources_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "asset_inventory.resources.list_.0"
    client = get_client(test_id)
    client.asset_inventory.resources.list(
        page_size=50,
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/resources", {"page_size": "50"}, 1)


def test_assetInventory_resources_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_inventory.resources.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.asset_inventory.resources.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/resources", None, 1)


def test_assetInventory_resources_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.resources.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.resources.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/resources", None, 1)


def test_assetInventory_resources_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.resources.list_.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.resources.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/resources", None, 1)
