import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadGatewayError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    NotImplementedError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_redTeamV2_sessions_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.sessions.list(
        workflow_id="workflow_id",
        limit=50,
    )
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", {"limit": "50"}, 1)


def test_evaluations_redTeamV2_sessions_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.sessions.list(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", None, 1)


def test_evaluations_redTeamV2_sessions_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.sessions.list(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", None, 1)


def test_evaluations_redTeamV2_sessions_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.sessions.list(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", None, 1)


def test_evaluations_redTeamV2_sessions_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.sessions.list(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", None, 1)


def test_evaluations_redTeamV2_sessions_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.sessions.list(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", None, 1)


def test_evaluations_redTeamV2_sessions_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.list_.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.sessions.list(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions", None, 1)


def test_evaluations_redTeamV2_sessions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.sessions.get(
        workflow_id="workflow_id",
        session_id="session_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.sessions.get(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.sessions.get(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.sessions.get(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.sessions.get(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.sessions.get(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.sessions.get(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id", None, 1)


def test_evaluations_redTeamV2_sessions_runtime_session() -> None:
    """Test runtime_session endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.sessions.runtime_session(
        workflow_id="workflow_id",
        session_id="session_id",
    )
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_unauthorized_error() -> None:
    """Test runtime_session endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_forbidden_error() -> None:
    """Test runtime_session endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_not_found_error() -> None:
    """Test runtime_session endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_unprocessable_entity_error() -> None:
    """Test runtime_session endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_internal_server_error() -> None:
    """Test runtime_session endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_not_implemented_error() -> None:
    """Test runtime_session endpoint error response (NotImplementedError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.6"
    client = get_client(test_id)
    with pytest.raises(NotImplementedError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 501
    assert jsonable_encoder(exc_info.value.body) == {"errors": [{}, {}]}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_bad_gateway_error() -> None:
    """Test runtime_session endpoint error response (BadGatewayError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.7"
    client = get_client(test_id)
    with pytest.raises(BadGatewayError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 502
    assert jsonable_encoder(exc_info.value.body) == {"errors": [{}, {}]}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )


def test_evaluations_redTeamV2_sessions_runtime_session_throws_service_unavailable_error() -> None:
    """Test runtime_session endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.sessions.runtime_session.8"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.sessions.runtime_session(
            workflow_id="workflow_id",
            session_id="session_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/evaluations/v2/red-team/workflow_id/sessions/session_id/runtime-session", None, 1
    )
