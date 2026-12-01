import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, NotFoundError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_assets_customTags_update_v1() -> None:
    """Test update_v1 endpoint with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update_v1.0"
    client = get_client(test_id)
    client.asset_inventory.assets.custom_tags.update_v1(
        asset_id="asset_id",
        tag_name="tag_name",
        value="value",
    )
    verify_request_count(test_id, "PUT", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_v1_throws_unauthorized_error() -> None:
    """Test update_v1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.custom_tags.update_v1(
            asset_id="asset_id",
            tag_name="tag_name",
            value="value",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_v1_throws_forbidden_error() -> None:
    """Test update_v1 endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update_v1.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.custom_tags.update_v1(
            asset_id="asset_id",
            tag_name="tag_name",
            value="value",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_v1_throws_not_found_error() -> None:
    """Test update_v1 endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update_v1.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.custom_tags.update_v1(
            asset_id="asset_id",
            tag_name="tag_name",
            value="value",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_v1_throws_unprocessable_entity_error() -> None:
    """Test update_v1 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update_v1.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.custom_tags.update_v1(
            asset_id="asset_id",
            tag_name="tag_name",
            value="value",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_v1() -> None:
    """Test delete_v1 endpoint with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete_v1.0"
    client = get_client(test_id)
    client.asset_inventory.assets.custom_tags.delete_v1(
        asset_id="asset_id",
        tag_name="tag_name",
    )
    verify_request_count(test_id, "DELETE", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_v1_throws_unauthorized_error() -> None:
    """Test delete_v1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.custom_tags.delete_v1(
            asset_id="asset_id",
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_v1_throws_forbidden_error() -> None:
    """Test delete_v1 endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete_v1.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.custom_tags.delete_v1(
            asset_id="asset_id",
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_v1_throws_not_found_error() -> None:
    """Test delete_v1 endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete_v1.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.custom_tags.delete_v1(
            asset_id="asset_id",
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/asset-inventory/v1/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update.0"
    client = get_client(test_id)
    client.asset_inventory.assets.custom_tags.update(
        asset_id="asset_id",
        tag_name="tag_name",
        value="value",
    )
    verify_request_count(test_id, "PUT", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.custom_tags.update(
            asset_id="asset_id",
            tag_name="tag_name",
            value="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.custom_tags.update(
            asset_id="asset_id",
            tag_name="tag_name",
            value="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.custom_tags.update(
            asset_id="asset_id",
            tag_name="tag_name",
            value="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.update.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.custom_tags.update(
            asset_id="asset_id",
            tag_name="tag_name",
            value="x",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete.0"
    client = get_client(test_id)
    client.asset_inventory.assets.custom_tags.delete(
        asset_id="asset_id",
        tag_name="tag_name",
    )
    verify_request_count(test_id, "DELETE", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.custom_tags.delete(
            asset_id="asset_id",
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.custom_tags.delete(
            asset_id="asset_id",
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)


def test_assetInventory_assets_customTags_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.custom_tags.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.custom_tags.delete(
            asset_id="asset_id",
            tag_name="tag_name",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/asset-inventory/v2/assets/asset_id/custom-tags/tag_name", None, 1)
