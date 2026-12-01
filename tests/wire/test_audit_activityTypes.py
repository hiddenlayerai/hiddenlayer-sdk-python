import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_audit_activityTypes_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "audit.activity_types.list_.0"
    client = get_client(test_id)
    client.audit.activity_types.list()
    verify_request_count(test_id, "GET", "/audit/v3/activity-types", None, 1)


def test_audit_activityTypes_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "audit.activity_types.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.audit.activity_types.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/audit/v3/activity-types", None, 1)
