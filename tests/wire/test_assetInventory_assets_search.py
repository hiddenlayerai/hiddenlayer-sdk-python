import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import InternalServerError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_assets_search_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "asset_inventory.assets.search.list_.0"
    client = get_client(test_id)
    client.asset_inventory.assets.search.list(
        q="q",
        sort="+discovered_at",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/search", {"q": "q", "sort": "+discovered_at"}, 1)


def test_assetInventory_assets_search_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.search.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.search.list(
            q="x",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/search", {"q": "x"}, 1)


def test_assetInventory_assets_search_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.search.list_.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.search.list(
            q="x",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/search", {"q": "x"}, 1)


def test_assetInventory_assets_search_suggestions() -> None:
    """Test suggestions endpoint with WireMock"""
    test_id = "asset_inventory.assets.search.suggestions.0"
    client = get_client(test_id)
    client.asset_inventory.assets.search.suggestions(
        q="q",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/search/suggestions", {"q": "q"}, 1)


def test_assetInventory_assets_search_suggestions_throws_unprocessable_entity_error() -> None:
    """Test suggestions endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.search.suggestions.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.search.suggestions(
            q="x",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/search/suggestions", {"q": "x"}, 1)


def test_assetInventory_assets_search_suggestions_throws_internal_server_error() -> None:
    """Test suggestions endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.search.suggestions.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.search.suggestions(
            q="x",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/search/suggestions", {"q": "x"}, 1)
