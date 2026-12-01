import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    ServiceUnavailableError,
    TriageIssuePatchStatus,
    UnauthorizedError,
    UnprocessableEntityError,
    UnsupportedMediaTypeError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_triage_issues_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "triage.issues.list_.0"
    client = get_client(test_id)
    client.triage.issues.list(
        sort="+severity",
        limit=50,
    )
    verify_request_count(test_id, "GET", "/triage/v1/issues", {"sort": "+severity", "limit": "50"}, 1)


def test_triage_issues_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "triage.issues.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.triage.issues.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues", None, 1)


def test_triage_issues_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "triage.issues.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.triage.issues.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues", None, 1)


def test_triage_issues_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "triage.issues.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.triage.issues.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues", None, 1)


def test_triage_issues_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "triage.issues.list_.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.triage.issues.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues", None, 1)


def test_triage_issues_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "triage.issues.list_.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.triage.issues.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues", None, 1)


def test_triage_issues_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "triage.issues.list_.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.triage.issues.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues", None, 1)


def test_triage_issues_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "triage.issues.get.0"
    client = get_client(test_id)
    client.triage.issues.get(
        issue_id="TRI-1042",
    )
    verify_request_count(test_id, "GET", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "triage.issues.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.triage.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "triage.issues.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.triage.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "triage.issues.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.triage.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "triage.issues.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.triage.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "triage.issues.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.triage.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "triage.issues.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.triage.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "triage.issues.update.0"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="FALSE_POSITIVE",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_escalate_a_true_positive_and_raise_its_severity() -> None:
    """Test update endpoint (Escalate a true positive and raise its severity example) with WireMock"""
    test_id = "triage.issues.update.1"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="ESCALATED",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_pick_up_an_issue() -> None:
    """Test update endpoint (Pick up an issue example) with WireMock"""
    test_id = "triage.issues.update.2"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="INVESTIGATING",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_reopen_a_closed_issue() -> None:
    """Test update endpoint (Reopen a closed issue example) with WireMock"""
    test_id = "triage.issues.update.3"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="INVESTIGATING",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_retry_an_escalation_that_already_succeeded() -> None:
    """Test update endpoint (Retry an escalation that already succeeded example) with WireMock"""
    test_id = "triage.issues.update.4"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="ESCALATED",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_after_marking_a_false_positive() -> None:
    """Test update endpoint (After marking a false positive example) with WireMock"""
    test_id = "triage.issues.update.5"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="FALSE_POSITIVE",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_after_escalating() -> None:
    """Test update endpoint (After escalating example) with WireMock"""
    test_id = "triage.issues.update.6"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="FALSE_POSITIVE",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_after_a_retried_escalation_no_op() -> None:
    """Test update endpoint (After a retried escalation (no-op) example) with WireMock"""
    test_id = "triage.issues.update.7"
    client = get_client(test_id)
    client.triage.issues.update(
        issue_id="TRI-1042",
        request=TriageIssuePatchStatus(
            status="FALSE_POSITIVE",
        ),
    )
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/TRI-1042", None, 1)


def test_triage_issues_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "triage.issues.update.8"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "triage.issues.update.9"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "triage.issues.update.10"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "triage.issues.update.11"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "triage.issues.update.12"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_unsupported_media_type_error() -> None:
    """Test update endpoint error response (UnsupportedMediaTypeError) with WireMock"""
    test_id = "triage.issues.update.13"
    client = get_client(test_id)
    with pytest.raises(UnsupportedMediaTypeError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 415
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "triage.issues.update.14"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "triage.issues.update.15"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "triage.issues.update.16"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.triage.issues.update(
            issue_id="issue_id",
            request=TriageIssuePatchStatus(
                status={"key": "value"},
            ),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/triage/v1/issues/issue_id", None, 1)


def test_triage_issues_notes() -> None:
    """Test notes endpoint with WireMock"""
    test_id = "triage.issues.notes.0"
    client = get_client(test_id)
    client.triage.issues.notes(
        issue_id="TRI-1042",
        text="Asked the app owner whether this project is the red-team sandbox; holding until they reply.",
    )
    verify_request_count(test_id, "POST", "/triage/v1/issues/TRI-1042/notes", None, 1)


def test_triage_issues_notes_throws_bad_request_error() -> None:
    """Test notes endpoint error response (BadRequestError) with WireMock"""
    test_id = "triage.issues.notes.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_notes_throws_unauthorized_error() -> None:
    """Test notes endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "triage.issues.notes.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_notes_throws_forbidden_error() -> None:
    """Test notes endpoint error response (ForbiddenError) with WireMock"""
    test_id = "triage.issues.notes.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_notes_throws_not_found_error() -> None:
    """Test notes endpoint error response (NotFoundError) with WireMock"""
    test_id = "triage.issues.notes.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_notes_throws_unprocessable_entity_error() -> None:
    """Test notes endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "triage.issues.notes.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_notes_throws_internal_server_error() -> None:
    """Test notes endpoint error response (InternalServerError) with WireMock"""
    test_id = "triage.issues.notes.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_notes_throws_service_unavailable_error() -> None:
    """Test notes endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "triage.issues.notes.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.triage.issues.notes(
            issue_id="issue_id",
            text="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/triage/v1/issues/issue_id/notes", None, 1)


def test_triage_issues_source_events() -> None:
    """Test source_events endpoint with WireMock"""
    test_id = "triage.issues.source_events.0"
    client = get_client(test_id)
    client.triage.issues.source_events(
        issue_id="TRI-1042",
        limit=50,
    )
    verify_request_count(test_id, "GET", "/triage/v1/issues/TRI-1042/source-events", {"limit": "50"}, 1)


def test_triage_issues_source_events_throws_bad_request_error() -> None:
    """Test source_events endpoint error response (BadRequestError) with WireMock"""
    test_id = "triage.issues.source_events.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.triage.issues.source_events(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id/source-events", None, 1)


def test_triage_issues_source_events_throws_unauthorized_error() -> None:
    """Test source_events endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "triage.issues.source_events.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.triage.issues.source_events(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id/source-events", None, 1)


def test_triage_issues_source_events_throws_forbidden_error() -> None:
    """Test source_events endpoint error response (ForbiddenError) with WireMock"""
    test_id = "triage.issues.source_events.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.triage.issues.source_events(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id/source-events", None, 1)


def test_triage_issues_source_events_throws_not_found_error() -> None:
    """Test source_events endpoint error response (NotFoundError) with WireMock"""
    test_id = "triage.issues.source_events.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.triage.issues.source_events(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id/source-events", None, 1)


def test_triage_issues_source_events_throws_internal_server_error() -> None:
    """Test source_events endpoint error response (InternalServerError) with WireMock"""
    test_id = "triage.issues.source_events.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.triage.issues.source_events(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id/source-events", None, 1)


def test_triage_issues_source_events_throws_service_unavailable_error() -> None:
    """Test source_events endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "triage.issues.source_events.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.triage.issues.source_events(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/triage/v1/issues/issue_id/source-events", None, 1)
