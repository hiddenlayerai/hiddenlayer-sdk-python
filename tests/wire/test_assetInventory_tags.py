import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, UnauthorizedError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_tags_list_v1() -> None:
    """Test list_v1 endpoint with WireMock"""
    test_id = "asset_inventory.tags.list_v1.0"
    client = get_client(test_id)
    client.asset_inventory.tags.list_v1(
        sort="+name",
        page_size=50,
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/tags", {"sort": "+name", "page_size": "50"}, 1)


def test_assetInventory_tags_list_v1_throws_unauthorized_error() -> None:
    """Test list_v1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.tags.list_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.tags.list_v1()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/tags", None, 1)


def test_assetInventory_tags_list_v1_throws_forbidden_error() -> None:
    """Test list_v1 endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.tags.list_v1.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.tags.list_v1()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/tags", None, 1)


def test_assetInventory_tags_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "asset_inventory.tags.list_.0"
    client = get_client(test_id)
    client.asset_inventory.tags.list(
        sort="+name",
        page_size=50,
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v2/tags", {"sort": "+name", "page_size": "50"}, 1)


def test_assetInventory_tags_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.tags.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.tags.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/tags", None, 1)


def test_assetInventory_tags_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.tags.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.tags.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/tags", None, 1)
