import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    CreatePromptRequest,
    ForbiddenError,
    NotFoundError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_promptSets_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.prompt_sets.list_.0"
    client = get_client(test_id)
    client.evaluations.prompt_sets.list()
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.prompt_sets.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.prompt_sets.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.prompt_sets.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.prompt_sets.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.prompt_sets.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.prompt_sets.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.prompt_sets.create.0"
    client = get_client(test_id)
    client.evaluations.prompt_sets.create(
        name="name",
        provider="provider",
        prompts=[
            CreatePromptRequest(
                user_prompt="user_prompt",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.prompt_sets.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.prompt_sets.create(
            name="name",
            provider="provider",
            prompts=[
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.prompt_sets.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.prompt_sets.create(
            name="name",
            provider="provider",
            prompts=[
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.prompt_sets.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.prompt_sets.create(
            name="name",
            provider="provider",
            prompts=[
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "evaluations.prompt_sets.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.evaluations.prompt_sets.create(
            name="name",
            provider="provider",
            prompts=[
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.prompt_sets.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.prompt_sets.create(
            name="name",
            provider="provider",
            prompts=[
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
                CreatePromptRequest(
                    user_prompt="user_prompt",
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/prompt-sets", None, 1)


def test_evaluations_promptSets_mutations() -> None:
    """Test mutations endpoint with WireMock"""
    test_id = "evaluations.prompt_sets.mutations.0"
    client = get_client(test_id)
    client.evaluations.prompt_sets.mutations()
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/mutations", None, 1)


def test_evaluations_promptSets_mutations_throws_unauthorized_error() -> None:
    """Test mutations endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.prompt_sets.mutations.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.prompt_sets.mutations()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/mutations", None, 1)


def test_evaluations_promptSets_mutations_throws_forbidden_error() -> None:
    """Test mutations endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.prompt_sets.mutations.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.prompt_sets.mutations()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/mutations", None, 1)


def test_evaluations_promptSets_mutations_throws_unprocessable_entity_error() -> None:
    """Test mutations endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.prompt_sets.mutations.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.prompt_sets.mutations()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/mutations", None, 1)


def test_evaluations_promptSets_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.prompt_sets.delete.0"
    client = get_client(test_id)
    client.evaluations.prompt_sets.delete(
        prompt_set_id="prompt_set_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v1/prompt-sets/prompt_set_id", None, 1)


def test_evaluations_promptSets_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.prompt_sets.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.prompt_sets.delete(
            prompt_set_id="prompt_set_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/prompt-sets/prompt_set_id", None, 1)


def test_evaluations_promptSets_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.prompt_sets.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.prompt_sets.delete(
            prompt_set_id="prompt_set_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/prompt-sets/prompt_set_id", None, 1)


def test_evaluations_promptSets_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.prompt_sets.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.prompt_sets.delete(
            prompt_set_id="prompt_set_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/prompt-sets/prompt_set_id", None, 1)


def test_evaluations_promptSets_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.prompt_sets.delete.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.prompt_sets.delete(
            prompt_set_id="prompt_set_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/prompt-sets/prompt_set_id", None, 1)


def test_evaluations_promptSets_csv() -> None:
    """Test csv endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.prompt_sets.csv.0"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.evaluations.prompt_sets.csv(
            prompt_set_id="prompt_set_id",
        ):
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/prompt_set_id/csv", None, 1)


def test_evaluations_promptSets_csv_throws_forbidden_error() -> None:
    """Test csv endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.prompt_sets.csv.1"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.evaluations.prompt_sets.csv(
            prompt_set_id="prompt_set_id",
        ):
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/prompt_set_id/csv", None, 1)


def test_evaluations_promptSets_csv_throws_not_found_error() -> None:
    """Test csv endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.prompt_sets.csv.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        for _ in client.evaluations.prompt_sets.csv(
            prompt_set_id="prompt_set_id",
        ):
            pass
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/prompt_set_id/csv", None, 1)


def test_evaluations_promptSets_csv_throws_unprocessable_entity_error() -> None:
    """Test csv endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.prompt_sets.csv.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        for _ in client.evaluations.prompt_sets.csv(
            prompt_set_id="prompt_set_id",
        ):
            pass
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/prompt-sets/prompt_set_id/csv", None, 1)
