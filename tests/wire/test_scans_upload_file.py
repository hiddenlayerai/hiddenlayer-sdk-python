import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_scans_upload_file_add() -> None:
    """Test add endpoint with WireMock"""
    test_id = "scans.upload.file.add.0"
    client = get_client(test_id)
    client.scans.upload.file.add(
        scan_id="00000000-0000-0000-0000-000000000000",
        file_content_length=1000000,
        file_name="exampleFile.txt",
    )
    verify_request_count(test_id, "POST", "/scan/v3/upload/00000000-0000-0000-0000-000000000000/file", None, 1)


def test_scans_upload_file_add_throws_bad_request_error() -> None:
    """Test add endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.upload.file.add.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.upload.file.add(
            scan_id="scan_id",
            file_content_length=1000000,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/upload/scan_id/file", None, 1)


def test_scans_upload_file_add_throws_unprocessable_entity_error() -> None:
    """Test add endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.upload.file.add.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.upload.file.add(
            scan_id="scan_id",
            file_content_length=1000000,
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/upload/scan_id/file", None, 1)


def test_scans_upload_file_complete() -> None:
    """Test complete endpoint with WireMock"""
    test_id = "scans.upload.file.complete.0"
    client = get_client(test_id)
    client.scans.upload.file.complete(
        scan_id="00000000-0000-0000-0000-000000000000",
        file_id="file_id",
    )
    verify_request_count(test_id, "PATCH", "/scan/v3/upload/00000000-0000-0000-0000-000000000000/file/file_id", None, 1)


def test_scans_upload_file_complete_throws_bad_request_error() -> None:
    """Test complete endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.upload.file.complete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.upload.file.complete(
            scan_id="scan_id",
            file_id="file_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/scan/v3/upload/scan_id/file/file_id", None, 1)


def test_scans_upload_file_complete_throws_unprocessable_entity_error() -> None:
    """Test complete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.upload.file.complete.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.upload.file.complete(
            scan_id="scan_id",
            file_id="file_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/scan/v3/upload/scan_id/file/file_id", None, 1)
