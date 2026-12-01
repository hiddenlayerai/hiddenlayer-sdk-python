import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import NotFoundError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_relationships_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "asset_inventory.relationships.get.0"
    client = get_client(test_id)
    client.asset_inventory.relationships.get(
        relationship_id="relationship_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/relationships/relationship_id", None, 1)


def test_assetInventory_relationships_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.relationships.get.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.relationships.get(
            relationship_id="relationship_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/relationships/relationship_id", None, 1)


def test_assetInventory_relationships_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.relationships.get.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.relationships.get(
            relationship_id="relationship_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/relationships/relationship_id", None, 1)
