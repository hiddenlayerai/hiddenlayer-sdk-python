import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, UnauthorizedError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_discoveredTags_values_v1() -> None:
    """Test values_v1 endpoint with WireMock"""
    test_id = "asset_inventory.discovered_tags.values_v1.0"
    client = get_client(test_id)
    client.asset_inventory.discovered_tags.values_v1(
        tag_name="tag_name",
        sort="+value",
        page_size=50,
    )
    verify_request_count(
        test_id, "GET", "/asset-inventory/v1/discovered-tags/tag_name/values", {"sort": "+value", "page_size": "50"}, 1
    )


def test_assetInventory_discoveredTags_values_v1_throws_unauthorized_error() -> None:
    """Test values_v1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.discovered_tags.values_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.discovered_tags.values_v1(
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/discovered-tags/tag_name/values", None, 1)


def test_assetInventory_discoveredTags_values_v1_throws_forbidden_error() -> None:
    """Test values_v1 endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.discovered_tags.values_v1.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.discovered_tags.values_v1(
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/discovered-tags/tag_name/values", None, 1)


def test_assetInventory_discoveredTags_values() -> None:
    """Test values endpoint with WireMock"""
    test_id = "asset_inventory.discovered_tags.values.0"
    client = get_client(test_id)
    client.asset_inventory.discovered_tags.values(
        tag_name="tag_name",
        sort="+value",
        page_size=50,
    )
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/discovered-tags/tag_name/values", {"sort": "+value", "page_size": "50"}, 1
    )


def test_assetInventory_discoveredTags_values_throws_unauthorized_error() -> None:
    """Test values endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.discovered_tags.values.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.discovered_tags.values(
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/discovered-tags/tag_name/values", None, 1)


def test_assetInventory_discoveredTags_values_throws_forbidden_error() -> None:
    """Test values endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.discovered_tags.values.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.discovered_tags.values(
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/discovered-tags/tag_name/values", None, 1)
