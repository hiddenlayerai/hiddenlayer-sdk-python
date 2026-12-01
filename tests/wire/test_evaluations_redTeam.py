import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_redTeam_target_models() -> None:
    """Test target_models endpoint with WireMock"""
    test_id = "evaluations.red_team.target_models.0"
    client = get_client(test_id)
    client.evaluations.red_team.target_models()
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/target-models", None, 1)


def test_evaluations_redTeam_target_models_throws_unauthorized_error() -> None:
    """Test target_models endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.target_models.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.target_models()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/target-models", None, 1)


def test_evaluations_redTeam_target_models_throws_forbidden_error() -> None:
    """Test target_models endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.target_models.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.target_models()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/target-models", None, 1)


def test_evaluations_redTeam_target_models_throws_internal_server_error() -> None:
    """Test target_models endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team.target_models.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team.target_models()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/target-models", None, 1)


def test_evaluations_redTeam_target_models_throws_service_unavailable_error() -> None:
    """Test target_models endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team.target_models.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team.target_models()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/target-models", None, 1)


def test_evaluations_redTeam_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.red_team.list_.0"
    client = get_client(test_id)
    client.evaluations.red_team.list()
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.red_team.create.0"
    client = get_client(test_id)
    client.evaluations.red_team.create(
        name="name",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.create(
            name="name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.create(
            name="name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.create(
            name="name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.create.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.create(
            name="name",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team", None, 1)


def test_evaluations_redTeam_retrieve_status() -> None:
    """Test retrieve_status endpoint with WireMock"""
    test_id = "evaluations.red_team.retrieve_status.0"
    client = get_client(test_id)
    client.evaluations.red_team.retrieve_status(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeam_retrieve_status_throws_unauthorized_error() -> None:
    """Test retrieve_status endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_status.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.retrieve_status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeam_retrieve_status_throws_forbidden_error() -> None:
    """Test retrieve_status endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_status.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.retrieve_status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeam_retrieve_status_throws_not_found_error() -> None:
    """Test retrieve_status endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_status.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.retrieve_status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeam_retrieve_status_throws_unprocessable_entity_error() -> None:
    """Test retrieve_status endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_status.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.retrieve_status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeam_retrieve_next_action() -> None:
    """Test retrieve_next_action endpoint with WireMock"""
    test_id = "evaluations.red_team.retrieve_next_action.0"
    client = get_client(test_id)
    client.evaluations.red_team.retrieve_next_action(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeam_retrieve_next_action_throws_unauthorized_error() -> None:
    """Test retrieve_next_action endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_next_action.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.retrieve_next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeam_retrieve_next_action_throws_forbidden_error() -> None:
    """Test retrieve_next_action endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_next_action.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.retrieve_next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeam_retrieve_next_action_throws_not_found_error() -> None:
    """Test retrieve_next_action endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_next_action.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.retrieve_next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeam_retrieve_next_action_throws_unprocessable_entity_error() -> None:
    """Test retrieve_next_action endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_next_action.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.retrieve_next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeam_submit_target_response() -> None:
    """Test submit_target_response endpoint with WireMock"""
    test_id = "evaluations.red_team.submit_target_response.0"
    client = get_client(test_id)
    client.evaluations.red_team.submit_target_response(
        workflow_id="workflow_id",
        session_id="session_id",
        target_response="target_response",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeam_submit_target_response_throws_bad_request_error() -> None:
    """Test submit_target_response endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.submit_target_response.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.submit_target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeam_submit_target_response_throws_unauthorized_error() -> None:
    """Test submit_target_response endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.submit_target_response.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.submit_target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeam_submit_target_response_throws_forbidden_error() -> None:
    """Test submit_target_response endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.submit_target_response.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.submit_target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeam_submit_target_response_throws_not_found_error() -> None:
    """Test submit_target_response endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.submit_target_response.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.submit_target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeam_submit_target_response_throws_unprocessable_entity_error() -> None:
    """Test submit_target_response endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.submit_target_response.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.submit_target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeam_retrieve_evaluation_results() -> None:
    """Test retrieve_evaluation_results endpoint with WireMock"""
    test_id = "evaluations.red_team.retrieve_evaluation_results.0"
    client = get_client(test_id)
    client.evaluations.red_team.retrieve_evaluation_results(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_retrieve_evaluation_results_throws_unauthorized_error() -> None:
    """Test retrieve_evaluation_results endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_evaluation_results.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.retrieve_evaluation_results(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_retrieve_evaluation_results_throws_forbidden_error() -> None:
    """Test retrieve_evaluation_results endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_evaluation_results.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.retrieve_evaluation_results(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_retrieve_evaluation_results_throws_not_found_error() -> None:
    """Test retrieve_evaluation_results endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_evaluation_results.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.retrieve_evaluation_results(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_retrieve_evaluation_results_throws_unprocessable_entity_error() -> None:
    """Test retrieve_evaluation_results endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.retrieve_evaluation_results.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.retrieve_evaluation_results(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.red_team.delete.0"
    client = get_client(test_id)
    client.evaluations.red_team.delete(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.delete.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/workflow_id", None, 1)


def test_evaluations_redTeam_terminate() -> None:
    """Test terminate endpoint with WireMock"""
    test_id = "evaluations.red_team.terminate.0"
    client = get_client(test_id)
    client.evaluations.red_team.terminate(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/jobs/workflow_id/termination", None, 1)


def test_evaluations_redTeam_terminate_throws_unauthorized_error() -> None:
    """Test terminate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.terminate.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.terminate(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/jobs/workflow_id/termination", None, 1)


def test_evaluations_redTeam_terminate_throws_forbidden_error() -> None:
    """Test terminate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.terminate.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.terminate(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/jobs/workflow_id/termination", None, 1)


def test_evaluations_redTeam_terminate_throws_not_found_error() -> None:
    """Test terminate endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.terminate.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.terminate(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/jobs/workflow_id/termination", None, 1)


def test_evaluations_redTeam_terminate_throws_unprocessable_entity_error() -> None:
    """Test terminate endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.terminate.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.terminate(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/jobs/workflow_id/termination", None, 1)


def test_evaluations_redTeam_simulated() -> None:
    """Test simulated endpoint with WireMock"""
    test_id = "evaluations.red_team.simulated.0"
    client = get_client(test_id)
    client.evaluations.red_team.simulated(
        name="name",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/simulated", None, 1)


def test_evaluations_redTeam_simulated_throws_bad_request_error() -> None:
    """Test simulated endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.simulated.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.simulated(
            name="name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/simulated", None, 1)


def test_evaluations_redTeam_simulated_throws_unauthorized_error() -> None:
    """Test simulated endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.simulated.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.simulated(
            name="name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/simulated", None, 1)


def test_evaluations_redTeam_simulated_throws_forbidden_error() -> None:
    """Test simulated endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.simulated.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.simulated(
            name="name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/simulated", None, 1)


def test_evaluations_redTeam_simulated_throws_unprocessable_entity_error() -> None:
    """Test simulated endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.simulated.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.simulated(
            name="name",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/simulated", None, 1)


def test_evaluations_redTeam_simulated_throws_service_unavailable_error() -> None:
    """Test simulated endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team.simulated.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team.simulated(
            name="name",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/simulated", None, 1)


def test_evaluations_redTeam_csv() -> None:
    """Test csv endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.csv.0"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.evaluations.red_team.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeam_csv_throws_forbidden_error() -> None:
    """Test csv endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.csv.1"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.evaluations.red_team.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeam_csv_throws_not_found_error() -> None:
    """Test csv endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.csv.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        for _ in client.evaluations.red_team.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeam_csv_throws_unprocessable_entity_error() -> None:
    """Test csv endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.csv.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        for _ in client.evaluations.red_team.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/workflow_id/csv", None, 1)
