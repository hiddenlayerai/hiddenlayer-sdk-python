import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_audit_entries_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "audit.entries.list_.0"
    client = get_client(test_id)
    client.audit.entries.list(
        start_time=datetime.datetime.fromisoformat("2025-05-27T00:00:00+00:00"),
        end_time=datetime.datetime.fromisoformat("2025-05-27T23:59:59+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/audit/v3/entries",
        {"start_time": "2025-05-27T00:00:00Z", "end_time": "2025-05-27T23:59:59Z"},
        1,
    )


def test_audit_entries_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "audit.entries.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.audit.entries.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/audit/v3/entries", None, 1)


def test_audit_entries_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "audit.entries.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.audit.entries.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/audit/v3/entries", None, 1)
