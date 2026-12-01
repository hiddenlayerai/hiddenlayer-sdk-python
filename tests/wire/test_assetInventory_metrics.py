import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, InternalServerError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_metrics_provider_counts_v1() -> None:
    """Test provider_counts_v1 endpoint with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts_v1.0"
    client = get_client(test_id)
    client.asset_inventory.metrics.provider_counts_v1()
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_provider_counts_v1_throws_unprocessable_entity_error() -> None:
    """Test provider_counts_v1 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.metrics.provider_counts_v1()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_provider_counts_v1_throws_internal_server_error() -> None:
    """Test provider_counts_v1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts_v1.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.metrics.provider_counts_v1()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_region_counts_v1() -> None:
    """Test region_counts_v1 endpoint with WireMock"""
    test_id = "asset_inventory.metrics.region_counts_v1.0"
    client = get_client(test_id)
    client.asset_inventory.metrics.region_counts_v1()
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/region-counts", None, 1)


def test_assetInventory_metrics_region_counts_v1_throws_unprocessable_entity_error() -> None:
    """Test region_counts_v1 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.metrics.region_counts_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.metrics.region_counts_v1()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/region-counts", None, 1)


def test_assetInventory_metrics_region_counts_v1_throws_internal_server_error() -> None:
    """Test region_counts_v1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.metrics.region_counts_v1.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.metrics.region_counts_v1()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/region-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_v1() -> None:
    """Test asset_type_counts_v1 endpoint with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts_v1.0"
    client = get_client(test_id)
    client.asset_inventory.metrics.asset_type_counts_v1()
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_v1_throws_unprocessable_entity_error() -> None:
    """Test asset_type_counts_v1 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.metrics.asset_type_counts_v1()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_v1_throws_internal_server_error() -> None:
    """Test asset_type_counts_v1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts_v1.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.metrics.asset_type_counts_v1()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_provider_counts() -> None:
    """Test provider_counts endpoint with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts.0"
    client = get_client(test_id)
    client.asset_inventory.metrics.provider_counts()
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_provider_counts_throws_unauthorized_error() -> None:
    """Test provider_counts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.metrics.provider_counts()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_provider_counts_throws_forbidden_error() -> None:
    """Test provider_counts endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.metrics.provider_counts()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_provider_counts_throws_unprocessable_entity_error() -> None:
    """Test provider_counts endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.metrics.provider_counts()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_provider_counts_throws_internal_server_error() -> None:
    """Test provider_counts endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.metrics.provider_counts.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.metrics.provider_counts()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/provider-counts", None, 1)


def test_assetInventory_metrics_region_counts() -> None:
    """Test region_counts endpoint with WireMock"""
    test_id = "asset_inventory.metrics.region_counts.0"
    client = get_client(test_id)
    client.asset_inventory.metrics.region_counts()
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/region-counts", None, 1)


def test_assetInventory_metrics_region_counts_throws_unauthorized_error() -> None:
    """Test region_counts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.metrics.region_counts.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.metrics.region_counts()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/region-counts", None, 1)


def test_assetInventory_metrics_region_counts_throws_forbidden_error() -> None:
    """Test region_counts endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.metrics.region_counts.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.metrics.region_counts()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/region-counts", None, 1)


def test_assetInventory_metrics_region_counts_throws_unprocessable_entity_error() -> None:
    """Test region_counts endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.metrics.region_counts.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.metrics.region_counts()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/region-counts", None, 1)


def test_assetInventory_metrics_region_counts_throws_internal_server_error() -> None:
    """Test region_counts endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.metrics.region_counts.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.metrics.region_counts()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/region-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts() -> None:
    """Test asset_type_counts endpoint with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts.0"
    client = get_client(test_id)
    client.asset_inventory.metrics.asset_type_counts()
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_throws_unauthorized_error() -> None:
    """Test asset_type_counts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.metrics.asset_type_counts()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_throws_forbidden_error() -> None:
    """Test asset_type_counts endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.metrics.asset_type_counts()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_throws_unprocessable_entity_error() -> None:
    """Test asset_type_counts endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.metrics.asset_type_counts()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/asset-type-counts", None, 1)


def test_assetInventory_metrics_asset_type_counts_throws_internal_server_error() -> None:
    """Test asset_type_counts endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.metrics.asset_type_counts.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.metrics.asset_type_counts()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/metrics/asset-type-counts", None, 1)
