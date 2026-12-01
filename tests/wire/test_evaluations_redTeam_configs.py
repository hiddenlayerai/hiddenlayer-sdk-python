import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_redTeam_configs_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.red_team.configs.list_.0"
    client = get_client(test_id)
    client.evaluations.red_team.configs.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs", {"limit": "50"}, 1)


def test_evaluations_redTeam_configs_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.configs.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.configs.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.configs.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.configs.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.configs.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.configs.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.configs.list_.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.configs.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.red_team.configs.create.0"
    client = get_client(test_id)
    client.evaluations.red_team.configs.create(
        name="name",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.configs.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.configs.create(
            name="name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.configs.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.configs.create(
            name="name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.configs.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.configs.create(
            name="name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "evaluations.red_team.configs.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.evaluations.red_team.configs.create(
            name="name",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.configs.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.configs.create(
            name="name",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team.configs.create.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team.configs.create(
            name="name",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/red-team/configs", None, 1)


def test_evaluations_redTeam_configs_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "evaluations.red_team.configs.get.0"
    client = get_client(test_id)
    client.evaluations.red_team.configs.get(
        config_id="config_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.configs.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.configs.get(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.configs.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.configs.get(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.configs.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.configs.get(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.configs.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.configs.get(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.red_team.configs.delete.0"
    client = get_client(test_id)
    client.evaluations.red_team.configs.delete(
        config_id="config_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.configs.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.configs.delete(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.configs.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.configs.delete(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.configs.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.configs.delete(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.configs.delete.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.configs.delete(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "evaluations.red_team.configs.update.0"
    client = get_client(test_id)
    client.evaluations.red_team.configs.update(
        config_id="config_id",
    )
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)


def test_evaluations_redTeam_configs_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "evaluations.red_team.configs.update.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.evaluations.red_team.configs.update(
            config_id="config_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/evaluations/v1/red-team/configs/config_id", None, 1)
