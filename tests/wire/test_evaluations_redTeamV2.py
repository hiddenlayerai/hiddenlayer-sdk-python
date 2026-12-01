import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ContentTooLargeError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    RedTeamCreateRunRequest_Single,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_redTeamV2_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.list_.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team", {"limit": "50"}, 1)


def test_evaluations_redTeamV2_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.list_.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.create.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.create(
        request=RedTeamCreateRunRequest_Single(
            name="name",
        ),
    )
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team_v2.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team_v2.create(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.create(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.create(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create_throws_content_too_large_error() -> None:
    """Test create endpoint error response (ContentTooLargeError) with WireMock"""
    test_id = "evaluations.red_team_v2.create.4"
    client = get_client(test_id)
    with pytest.raises(ContentTooLargeError) as exc_info:
        client.evaluations.red_team_v2.create(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 413
    assert jsonable_encoder(exc_info.value.body) == {"errors": [{}, {}]}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.create(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.create.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.create(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team", None, 1)


def test_evaluations_redTeamV2_simulated() -> None:
    """Test simulated endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.simulated(
        request=RedTeamCreateRunRequest_Single(
            name="name",
        ),
    )
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_bad_request_error() -> None:
    """Test simulated endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_unauthorized_error() -> None:
    """Test simulated endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_forbidden_error() -> None:
    """Test simulated endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_content_too_large_error() -> None:
    """Test simulated endpoint error response (ContentTooLargeError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.4"
    client = get_client(test_id)
    with pytest.raises(ContentTooLargeError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 413
    assert jsonable_encoder(exc_info.value.body) == {"errors": [{}, {}]}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_unprocessable_entity_error() -> None:
    """Test simulated endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_internal_server_error() -> None:
    """Test simulated endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_simulated_throws_service_unavailable_error() -> None:
    """Test simulated endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.simulated.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.simulated(
            request=RedTeamCreateRunRequest_Single(
                name="x",
            ),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/simulated", None, 1)


def test_evaluations_redTeamV2_settings() -> None:
    """Test settings endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.settings.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.settings()
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/settings", None, 1)


def test_evaluations_redTeamV2_settings_throws_unauthorized_error() -> None:
    """Test settings endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.settings.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.settings()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/settings", None, 1)


def test_evaluations_redTeamV2_settings_throws_forbidden_error() -> None:
    """Test settings endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.settings.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.settings()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/settings", None, 1)


def test_evaluations_redTeamV2_settings_throws_internal_server_error() -> None:
    """Test settings endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.settings.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.settings()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/settings", None, 1)


def test_evaluations_redTeamV2_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.get.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.get(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.delete.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.delete(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.delete.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.delete.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.delete.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v2/red-team/workflow_id", None, 1)


def test_evaluations_redTeamV2_status() -> None:
    """Test status endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.status.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.status(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_status_throws_unauthorized_error() -> None:
    """Test status endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.status.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_status_throws_forbidden_error() -> None:
    """Test status endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.status.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_status_throws_not_found_error() -> None:
    """Test status endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.status.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_status_throws_unprocessable_entity_error() -> None:
    """Test status endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.status.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_status_throws_internal_server_error() -> None:
    """Test status endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.status.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_status_throws_service_unavailable_error() -> None:
    """Test status endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.status.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/status", None, 1)


def test_evaluations_redTeamV2_next_action() -> None:
    """Test next_action endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.next_action(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_next_action_throws_unauthorized_error() -> None:
    """Test next_action endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_next_action_throws_forbidden_error() -> None:
    """Test next_action endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_next_action_throws_not_found_error() -> None:
    """Test next_action endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_next_action_throws_unprocessable_entity_error() -> None:
    """Test next_action endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_next_action_throws_internal_server_error() -> None:
    """Test next_action endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.red_team_v2.next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_next_action_throws_service_unavailable_error() -> None:
    """Test next_action endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.next_action.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team_v2.next_action(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/next-action", None, 1)


def test_evaluations_redTeamV2_target_response() -> None:
    """Test target_response endpoint with WireMock"""
    test_id = "evaluations.red_team_v2.target_response.0"
    client = get_client(test_id)
    client.evaluations.red_team_v2.target_response(
        workflow_id="workflow_id",
        session_id="session_id",
        target_response="target_response",
    )
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeamV2_target_response_throws_bad_request_error() -> None:
    """Test target_response endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team_v2.target_response.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team_v2.target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeamV2_target_response_throws_unauthorized_error() -> None:
    """Test target_response endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.target_response.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team_v2.target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeamV2_target_response_throws_forbidden_error() -> None:
    """Test target_response endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.target_response.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team_v2.target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeamV2_target_response_throws_not_found_error() -> None:
    """Test target_response endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.target_response.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team_v2.target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeamV2_target_response_throws_unprocessable_entity_error() -> None:
    """Test target_response endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.target_response.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team_v2.target_response(
            workflow_id="workflow_id",
            session_id="session_id",
            target_response="target_response",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v2/red-team/workflow_id/target-response", None, 1)


def test_evaluations_redTeamV2_csv() -> None:
    """Test csv endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team_v2.csv.0"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.evaluations.red_team_v2.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeamV2_csv_throws_forbidden_error() -> None:
    """Test csv endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team_v2.csv.1"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.evaluations.red_team_v2.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeamV2_csv_throws_not_found_error() -> None:
    """Test csv endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team_v2.csv.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        for _ in client.evaluations.red_team_v2.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeamV2_csv_throws_unprocessable_entity_error() -> None:
    """Test csv endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team_v2.csv.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        for _ in client.evaluations.red_team_v2.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeamV2_csv_throws_internal_server_error() -> None:
    """Test csv endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.red_team_v2.csv.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        for _ in client.evaluations.red_team_v2.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/csv", None, 1)


def test_evaluations_redTeamV2_csv_throws_service_unavailable_error() -> None:
    """Test csv endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team_v2.csv.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        for _ in client.evaluations.red_team_v2.csv(
            workflow_id="workflow_id",
        ):
            pass
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v2/red-team/workflow_id/csv", None, 1)
