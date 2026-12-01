import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ForbiddenError, NotFoundError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_scans_results_list_files() -> None:
    """Test list_files endpoint with WireMock"""
    test_id = "scans.results.list_files.0"
    client = get_client(test_id)
    client.scans.results.list_files(
        scan_id="00000000-0000-0000-0000-000000000000",
        page_size=50,
        sort="-compliance_verdict,+severity_order",
    )
    verify_request_count(
        test_id,
        "GET",
        "/scan/v3/results/00000000-0000-0000-0000-000000000000/files",
        {"page_size": "50", "sort": "-compliance_verdict,+severity_order"},
        1,
    )


def test_scans_results_list_files_throws_bad_request_error() -> None:
    """Test list_files endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.results.list_files.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.results.list_files(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/files", None, 1)


def test_scans_results_list_files_throws_not_found_error() -> None:
    """Test list_files endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.results.list_files.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.scans.results.list_files(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/files", None, 1)


def test_scans_results_list_files_throws_unprocessable_entity_error() -> None:
    """Test list_files endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.results.list_files.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.results.list_files(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/files", None, 1)


def test_scans_results_sarif() -> None:
    """Test sarif endpoint with WireMock"""
    test_id = "scans.results.sarif.0"
    client = get_client(test_id)
    client.scans.results.sarif(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/scan/v3/results/00000000-0000-0000-0000-000000000000/sarif", None, 1)


def test_scans_results_sarif_throws_bad_request_error() -> None:
    """Test sarif endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.results.sarif.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.results.sarif(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/sarif", None, 1)


def test_scans_results_sarif_throws_not_found_error() -> None:
    """Test sarif endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.results.sarif.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.scans.results.sarif(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/sarif", None, 1)


def test_scans_results_retrieve_summary() -> None:
    """Test retrieve_summary endpoint with WireMock"""
    test_id = "scans.results.retrieve_summary.0"
    client = get_client(test_id)
    client.scans.results.retrieve_summary(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/scan/v3/results/00000000-0000-0000-0000-000000000000/summary", None, 1)


def test_scans_results_retrieve_summary_throws_bad_request_error() -> None:
    """Test retrieve_summary endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.results.retrieve_summary.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.results.retrieve_summary(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/summary", None, 1)


def test_scans_results_retrieve_summary_throws_unauthorized_error() -> None:
    """Test retrieve_summary endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "scans.results.retrieve_summary.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.scans.results.retrieve_summary(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/summary", None, 1)


def test_scans_results_retrieve_summary_throws_forbidden_error() -> None:
    """Test retrieve_summary endpoint error response (ForbiddenError) with WireMock"""
    test_id = "scans.results.retrieve_summary.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.scans.results.retrieve_summary(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/summary", None, 1)


def test_scans_results_retrieve_summary_throws_not_found_error() -> None:
    """Test retrieve_summary endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.results.retrieve_summary.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.scans.results.retrieve_summary(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/results/scan_id/summary", None, 1)
