import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder
from hiddenlayer.scan_indices.submission import ScanSubmissionSource, ScanSubmissionSourceSaas


def test_scanIndices_submission_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "scan_indices.submission.create.0"
    client = get_client(test_id)
    client.scan_indices.submission.create(
        scanner_type="hl_model_scanner",
        source=ScanSubmissionSource(
            saas=ScanSubmissionSourceSaas(
                requester_id="someone@hiddenlayer.com",
            ),
        ),
        scan_result={
            "file_results": [
                {
                    "status": "done",
                    "details": {"sha256": "fae6d75cb56ba5d9bf898b5b49a83d635668cf726f0a1b25cf7dbb1b299101d6"},
                }
            ]
        },
    )
    verify_request_count(test_id, "POST", "/scan-indices/v3/submission", None, 1)


def test_scanIndices_submission_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "scan_indices.submission.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scan_indices.submission.create(
            scanner_type="scanner_type",
            source=ScanSubmissionSource(),
            scan_result={"scan_result": {"key": "value"}},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan-indices/v3/submission", None, 1)
