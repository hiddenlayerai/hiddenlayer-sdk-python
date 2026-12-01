import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_redTeam_objectives_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.red_team.objectives.list_.0"
    client = get_client(test_id)
    client.evaluations.red_team.objectives.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives", {"limit": "50"}, 1)


def test_evaluations_redTeam_objectives_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.objectives.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.objectives.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.objectives.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.objectives.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.objectives.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.objectives.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.objectives.list_.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.objectives.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.red_team.objectives.create.0"
    client = get_client(test_id)
    client.evaluations.red_team.objectives.create(
        objective_name="objective_name",
        objective_description="objective_description",
        default_severity="CRITICAL",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.objectives.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.objectives.create(
            objective_name="objective_name",
            objective_description="objective_description",
            default_severity="CRITICAL",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.objectives.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.objectives.create(
            objective_name="objective_name",
            objective_description="objective_description",
            default_severity="CRITICAL",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.objectives.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.objectives.create(
            objective_name="objective_name",
            objective_description="objective_description",
            default_severity="CRITICAL",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "evaluations.red_team.objectives.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.evaluations.red_team.objectives.create(
            objective_name="objective_name",
            objective_description="objective_description",
            default_severity="CRITICAL",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.objectives.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.objectives.create(
            objective_name="objective_name",
            objective_description="objective_description",
            default_severity="CRITICAL",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/objectives", None, 1)


def test_evaluations_redTeam_objectives_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "evaluations.red_team.objectives.get.0"
    client = get_client(test_id)
    client.evaluations.red_team.objectives.get(
        objective_id="objective_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.objectives.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.objectives.get(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.objectives.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.objectives.get(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.objectives.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.objectives.get(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.objectives.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.objectives.get(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.red_team.objectives.delete.0"
    client = get_client(test_id)
    client.evaluations.red_team.objectives.delete(
        objective_id="objective_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.objectives.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.objectives.delete(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.objectives.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.objectives.delete(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.objectives.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.objectives.delete(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "evaluations.red_team.objectives.delete.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.evaluations.red_team.objectives.delete(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.objectives.delete.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.objectives.delete(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "evaluations.red_team.objectives.update.0"
    client = get_client(test_id)
    client.evaluations.red_team.objectives.update(
        objective_id="objective_id",
    )
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.objectives.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.objectives.update(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.objectives.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.objectives.update(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.objectives.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.objectives.update(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.objectives.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.objectives.update(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "evaluations.red_team.objectives.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.evaluations.red_team.objectives.update(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)


def test_evaluations_redTeam_objectives_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.objectives.update.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.objectives.update(
            objective_id="objective_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/objectives/objective_id", None, 1)
