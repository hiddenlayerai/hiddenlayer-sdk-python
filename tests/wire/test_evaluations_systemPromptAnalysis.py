import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    QuestionAnswer,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_systemPromptAnalysis_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.system_prompt_analysis.list_.0"
    client = get_client(test_id)
    client.evaluations.system_prompt_analysis.list()
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.system_prompt_analysis.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.system_prompt_analysis.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.system_prompt_analysis.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.system_prompt_analysis.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.system_prompt_analysis.create.0"
    client = get_client(test_id)
    client.evaluations.system_prompt_analysis.create(
        name="name",
        system_prompt="system_prompt",
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.system_prompt_analysis.create(
            name="name",
            system_prompt="system_prompt",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.system_prompt_analysis.create(
            name="name",
            system_prompt="system_prompt",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.system_prompt_analysis.create(
            name="name",
            system_prompt="system_prompt",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.create.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.system_prompt_analysis.create(
            name="name",
            system_prompt="system_prompt",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis", None, 1)


def test_evaluations_systemPromptAnalysis_status() -> None:
    """Test status endpoint with WireMock"""
    test_id = "evaluations.system_prompt_analysis.status.0"
    client = get_client(test_id)
    client.evaluations.system_prompt_analysis.status(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id/status", None, 1)


def test_evaluations_systemPromptAnalysis_status_throws_unauthorized_error() -> None:
    """Test status endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.status.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.system_prompt_analysis.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id/status", None, 1)


def test_evaluations_systemPromptAnalysis_status_throws_forbidden_error() -> None:
    """Test status endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.status.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.system_prompt_analysis.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id/status", None, 1)


def test_evaluations_systemPromptAnalysis_status_throws_not_found_error() -> None:
    """Test status endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.status.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.system_prompt_analysis.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id/status", None, 1)


def test_evaluations_systemPromptAnalysis_status_throws_unprocessable_entity_error() -> None:
    """Test status endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.status.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.system_prompt_analysis.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id/status", None, 1)


def test_evaluations_systemPromptAnalysis_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "evaluations.system_prompt_analysis.get.0"
    client = get_client(test_id)
    client.evaluations.system_prompt_analysis.get(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.system_prompt_analysis.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.system_prompt_analysis.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.system_prompt_analysis.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.system_prompt_analysis.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.get.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.system_prompt_analysis.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.system_prompt_analysis.delete.0"
    client = get_client(test_id)
    client.evaluations.system_prompt_analysis.delete(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.system_prompt_analysis.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.system_prompt_analysis.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.system_prompt_analysis.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.delete.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.system_prompt_analysis.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/system-prompt-analysis/workflow_id", None, 1)


def test_evaluations_systemPromptAnalysis_answers() -> None:
    """Test answers endpoint with WireMock"""
    test_id = "evaluations.system_prompt_analysis.answers.0"
    client = get_client(test_id)
    client.evaluations.system_prompt_analysis.answers(
        workflow_id="workflow_id",
        answers=[
            QuestionAnswer(
                question="question",
                answer="answer",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis/workflow_id/answers", None, 1)


def test_evaluations_systemPromptAnalysis_answers_throws_bad_request_error() -> None:
    """Test answers endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.answers.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.system_prompt_analysis.answers(
            workflow_id="workflow_id",
            answers=[
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis/workflow_id/answers", None, 1)


def test_evaluations_systemPromptAnalysis_answers_throws_unauthorized_error() -> None:
    """Test answers endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.answers.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.system_prompt_analysis.answers(
            workflow_id="workflow_id",
            answers=[
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis/workflow_id/answers", None, 1)


def test_evaluations_systemPromptAnalysis_answers_throws_forbidden_error() -> None:
    """Test answers endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.answers.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.system_prompt_analysis.answers(
            workflow_id="workflow_id",
            answers=[
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis/workflow_id/answers", None, 1)


def test_evaluations_systemPromptAnalysis_answers_throws_not_found_error() -> None:
    """Test answers endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.answers.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.system_prompt_analysis.answers(
            workflow_id="workflow_id",
            answers=[
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis/workflow_id/answers", None, 1)


def test_evaluations_systemPromptAnalysis_answers_throws_unprocessable_entity_error() -> None:
    """Test answers endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.system_prompt_analysis.answers.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.system_prompt_analysis.answers(
            workflow_id="workflow_id",
            answers=[
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
                QuestionAnswer(
                    question="question",
                    answer="answer",
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/system-prompt-analysis/workflow_id/answers", None, 1)
