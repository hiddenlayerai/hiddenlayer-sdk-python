import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, InternalServerError, NotFoundError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_annotations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "asset_inventory.annotations.get.0"
    client = get_client(test_id)
    client.asset_inventory.annotations.get(
        annotating_service="annotating_service",
        annotating_service_key="annotating_service_key",
    )
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/annotations/annotating_service/annotating_service_key", None, 1
    )


def test_assetInventory_annotations_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.annotations.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.annotations.get(
            annotating_service="annotating_service",
            annotating_service_key="annotating_service_key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/annotations/annotating_service/annotating_service_key", None, 1
    )


def test_assetInventory_annotations_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.annotations.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.annotations.get(
            annotating_service="annotating_service",
            annotating_service_key="annotating_service_key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/annotations/annotating_service/annotating_service_key", None, 1
    )


def test_assetInventory_annotations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.annotations.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.annotations.get(
            annotating_service="annotating_service",
            annotating_service_key="annotating_service_key",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/annotations/annotating_service/annotating_service_key", None, 1
    )


def test_assetInventory_annotations_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.annotations.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.annotations.get(
            annotating_service="annotating_service",
            annotating_service_key="annotating_service_key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/annotations/annotating_service/annotating_service_key", None, 1
    )


def test_assetInventory_annotations_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.annotations.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.annotations.get(
            annotating_service="annotating_service",
            annotating_service_key="annotating_service_key",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/asset-inventory/v2/annotations/annotating_service/annotating_service_key", None, 1
    )
