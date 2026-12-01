import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    AssetFilterV2,
    AssetFilterV2AnnotatingService,
    AssetFilterV2AssetType,
    AssetFilterV2Id,
    AttributeCondition,
    ForbiddenError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.asset_inventory.jobs import BulkCustomTagJobRequestV2Filter
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_jobs_custom_tags() -> None:
    """Test custom_tags endpoint with WireMock"""
    test_id = "asset_inventory.jobs.custom_tags.0"
    client = get_client(test_id)
    client.asset_inventory.jobs.custom_tags(
        filter=BulkCustomTagJobRequestV2Filter(
            assets=AssetFilterV2(
                asset_type=AssetFilterV2AssetType(
                    in_=["MODEL", "ENDPOINT"],
                ),
                annotating_service=AssetFilterV2AnnotatingService(
                    in_=["discovery"],
                ),
                attributes={
                    "provider": AttributeCondition(
                        eq="AWS",
                    ),
                    "region": AttributeCondition(
                        in_=["us-east-1", "eu-west-1"],
                    ),
                },
            ),
        ),
        action="PUT",
        body={
            "team": "ml-platform",
            "environment": "production",
            "cost-center": "ai-inference",
            "managed-by": "terraform",
            "data-classification": "confidential",
        },
    )
    verify_request_count(test_id, "POST", "/asset-inventory/v2/jobs/custom-tags", None, 1)


def test_assetInventory_jobs_custom_tags_remove_stale_tags_from_a_known_set_of_assets() -> None:
    """Test custom_tags endpoint (Remove stale tags from a known set of assets example) with WireMock"""
    test_id = "asset_inventory.jobs.custom_tags.1"
    client = get_client(test_id)
    client.asset_inventory.jobs.custom_tags(
        filter=BulkCustomTagJobRequestV2Filter(
            assets=AssetFilterV2(
                id=AssetFilterV2Id(
                    in_=["3f9a1c7e-4b2d-4e8a-9c1f-2a6b8d0e5f31", "7c2e5b90-1a3d-4f6c-8e9b-0d4a2c7f1b88"],
                ),
            ),
        ),
        action="DELETE",
        body={"0": "legacy-cost-center", "1": "temp-owner"},
    )
    verify_request_count(test_id, "POST", "/asset-inventory/v2/jobs/custom-tags", None, 1)


def test_assetInventory_jobs_custom_tags_throws_unauthorized_error() -> None:
    """Test custom_tags endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.jobs.custom_tags.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.jobs.custom_tags(
            filter=BulkCustomTagJobRequestV2Filter(
                assets=AssetFilterV2(),
            ),
            action="PUT",
            body={"body": "body"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/asset-inventory/v2/jobs/custom-tags", None, 1)


def test_assetInventory_jobs_custom_tags_throws_forbidden_error() -> None:
    """Test custom_tags endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.jobs.custom_tags.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.jobs.custom_tags(
            filter=BulkCustomTagJobRequestV2Filter(
                assets=AssetFilterV2(),
            ),
            action="PUT",
            body={"body": "body"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/asset-inventory/v2/jobs/custom-tags", None, 1)


def test_assetInventory_jobs_custom_tags_throws_unprocessable_entity_error() -> None:
    """Test custom_tags endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.jobs.custom_tags.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.jobs.custom_tags(
            filter=BulkCustomTagJobRequestV2Filter(
                assets=AssetFilterV2(),
            ),
            action="PUT",
            body={"body": "body"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/asset-inventory/v2/jobs/custom-tags", None, 1)
