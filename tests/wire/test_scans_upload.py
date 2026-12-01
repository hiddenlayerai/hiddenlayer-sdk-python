import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_scans_upload_start() -> None:
    """Test start endpoint with WireMock"""
    test_id = "scans.upload.start.0"
    client = get_client(test_id)
    client.scans.upload.start(
        model_version="model_version",
        model_name="model_name",
        requesting_entity="requesting_entity",
    )
    verify_request_count(test_id, "POST", "/scan/v3/upload", None, 1)


def test_scans_upload_start_throws_bad_request_error() -> None:
    """Test start endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.upload.start.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.upload.start(
            model_version="model_version",
            model_name="model_name",
            requesting_entity="requesting_entity",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/upload", None, 1)


def test_scans_upload_start_throws_unprocessable_entity_error() -> None:
    """Test start endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.upload.start.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.upload.start(
            model_version="model_version",
            model_name="model_name",
            requesting_entity="requesting_entity",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/upload", None, 1)


def test_scans_upload_complete_all() -> None:
    """Test complete_all endpoint with WireMock"""
    test_id = "scans.upload.complete_all.0"
    client = get_client(test_id)
    client.scans.upload.complete_all(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "PATCH", "/scan/v3/upload/00000000-0000-0000-0000-000000000000", None, 1)


def test_scans_upload_complete_all_throws_bad_request_error() -> None:
    """Test complete_all endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.upload.complete_all.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.upload.complete_all(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/scan/v3/upload/scan_id", None, 1)


def test_scans_upload_complete_all_throws_unprocessable_entity_error() -> None:
    """Test complete_all endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.upload.complete_all.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.upload.complete_all(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/scan/v3/upload/scan_id", None, 1)
