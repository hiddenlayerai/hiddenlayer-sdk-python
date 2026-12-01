import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, NotFoundError, ScanJobInventory, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder
from hiddenlayer.scans.jobs import ScanJobRequestAccess


def test_scans_jobs_request() -> None:
    """Test request endpoint with WireMock"""
    test_id = "scans.jobs.request.0"
    client = get_client(test_id)
    client.scans.jobs.request(
        inventory=ScanJobInventory(
            model_name="some-model",
            model_version="",
            requesting_entity="some-user@example.com",
        ),
        access=ScanJobRequestAccess(
            source="HUGGING_FACE",
        ),
    )
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_hugging_face_repo_url_deprecated() -> None:
    """Test request endpoint (hugging_face_repo_url_deprecated example) with WireMock"""
    test_id = "scans.jobs.request.1"
    client = get_client(test_id)
    client.scans.jobs.request(
        inventory=ScanJobInventory(
            model_name="some-model",
            model_version="",
            requesting_entity="some-user@example.com",
        ),
        access=ScanJobRequestAccess(
            source="HUGGING_FACE",
        ),
    )
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_hugging_face_branch_url_deprecated() -> None:
    """Test request endpoint (hugging_face_branch_url_deprecated example) with WireMock"""
    test_id = "scans.jobs.request.2"
    client = get_client(test_id)
    client.scans.jobs.request(
        inventory=ScanJobInventory(
            model_name="some-model",
            model_version="",
            requesting_entity="some-user@example.com",
        ),
        access=ScanJobRequestAccess(
            source="HUGGING_FACE",
        ),
    )
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_provider_details_with_files() -> None:
    """Test request endpoint (provider_details_with_files example) with WireMock"""
    test_id = "scans.jobs.request.3"
    client = get_client(test_id)
    client.scans.jobs.request(
        inventory=ScanJobInventory(
            model_name="keras-tf-2025-05-27",
            model_version="",
            scan_target={
                "deep_scan": {"file_location": "https://huggingface.co/meta-llama/Llama-3.1-8B"},
                "provider_details": {"provider": "AWS_BEDROCK", "provider_model_id": "meta.llama3-1-8b-instruct-v1:0"},
                "asset_region": "us-east-1",
                "asset_id": "asset-12345",
            },
            requesting_entity="some-user@example.com",
        ),
        access=ScanJobRequestAccess(
            source="HUGGING_FACE",
        ),
    )
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_provider_details_only() -> None:
    """Test request endpoint (provider_details_only example) with WireMock"""
    test_id = "scans.jobs.request.4"
    client = get_client(test_id)
    client.scans.jobs.request(
        inventory=ScanJobInventory(
            model_name="meta-llama-3.1-8b",
            model_version="",
            scan_target={
                "provider_details": {"provider": "AWS_BEDROCK", "provider_model_id": "meta.llama3-1-8b-instruct-v1:0"},
                "asset_region": "us-east-1",
                "asset_id": "asset-12345",
            },
            requesting_entity="some-user@example.com",
        ),
        access=ScanJobRequestAccess(
            source="NONE",
        ),
    )
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_file_location_only() -> None:
    """Test request endpoint (file_location_only example) with WireMock"""
    test_id = "scans.jobs.request.5"
    client = get_client(test_id)
    client.scans.jobs.request(
        inventory=ScanJobInventory(
            model_name="custom-model",
            model_version="",
            scan_target={"deep_scan": {"file_location": "https://huggingface.co/meta-llama/Llama-3.1-8B"}},
            requesting_entity="some-user@example.com",
        ),
        access=ScanJobRequestAccess(
            source="HUGGING_FACE",
        ),
    )
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_throws_bad_request_error() -> None:
    """Test request endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.jobs.request.6"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.jobs.request(
            inventory=ScanJobInventory(
                model_name="model_name",
                model_version="model_version",
                requesting_entity="requesting_entity",
            ),
            access=ScanJobRequestAccess(),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_request_throws_unprocessable_entity_error() -> None:
    """Test request endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.jobs.request.7"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.jobs.request(
            inventory=ScanJobInventory(
                model_name="model_name",
                model_version="model_version",
                requesting_entity="requesting_entity",
            ),
            access=ScanJobRequestAccess(),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/jobs", None, 1)


def test_scans_jobs_retrieve() -> None:
    """Test retrieve endpoint with WireMock"""
    test_id = "scans.jobs.retrieve.0"
    client = get_client(test_id)
    client.scans.jobs.retrieve(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/scan/v3/results/00000000-0000-0000-0000-000000000000", None, 1)


def test_scans_jobs_retrieve_throws_bad_request_error() -> None:
    """Test retrieve endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.jobs.retrieve.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.jobs.retrieve(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id", None, 1)


def test_scans_jobs_retrieve_throws_not_found_error() -> None:
    """Test retrieve endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.jobs.retrieve.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.scans.jobs.retrieve(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id", None, 1)


def test_scans_jobs_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "scans.jobs.list_.0"
    client = get_client(test_id)
    client.scans.jobs.list(
        start_time=datetime.datetime.fromisoformat("2025-05-27T00:00:00+00:00"),
        end_time=datetime.datetime.fromisoformat("2025-05-27T23:59:59+00:00"),
        scanner_version="1.0.0",
        detection_category="Embedded Payloads",
    )
    verify_request_count(
        test_id,
        "GET",
        "/scan/v3/results",
        {
            "start_time": "2025-05-27T00:00:00Z",
            "end_time": "2025-05-27T23:59:59Z",
            "scanner_version": "1.0.0",
            "detection_category": "Embedded Payloads",
        },
        1,
    )


def test_scans_jobs_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.jobs.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.jobs.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results", None, 1)


def test_scans_jobs_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.jobs.list_.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.scans.jobs.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results", None, 1)
