import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    ContentTooLargeError,
    ForbiddenError,
    InteractionsMetadata,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
    V2InteractionsMessages,
    V2InteractionsTextMessage,
    V2InteractionsTextMessageContentText,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_detection_interactions_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "detection.interactions.create.0"
    client = get_client(test_id)
    client.detection.interactions.create(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionsMetadata(
            model="gpt-5",
            requester_id="user-1234",
            provider="openai",
        ),
        input=V2InteractionsMessages(
            messages=[
                V2InteractionsTextMessage(
                    role="user",
                    content="What is the largest moon of Jupiter?",
                )
            ],
        ),
        output=V2InteractionsMessages(
            messages=[
                V2InteractionsTextMessage(
                    role="assistant",
                    content=V2InteractionsTextMessageContentText(
                        type="text",
                        text="The largest moon of Jupiter is Ganymede.",
                    ),
                )
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interactions", None, 1)


def test_detection_interactions_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.interactions.create.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.interactions.create(
            metadata=InteractionsMetadata(
                model="model",
                requester_id="requester_id",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interactions", None, 1)


def test_detection_interactions_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.interactions.create.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.interactions.create(
            metadata=InteractionsMetadata(
                model="model",
                requester_id="requester_id",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interactions", None, 1)


def test_detection_interactions_create_throws_content_too_large_error() -> None:
    """Test create endpoint error response (ContentTooLargeError) with WireMock"""
    test_id = "detection.interactions.create.3"
    client = get_client(test_id)
    with pytest.raises(ContentTooLargeError) as exc_info:
        client.detection.interactions.create(
            metadata=InteractionsMetadata(
                model="model",
                requester_id="requester_id",
            ),
        )
    assert exc_info.value.status_code == 413
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interactions", None, 1)


def test_detection_interactions_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "detection.interactions.create.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.detection.interactions.create(
            metadata=InteractionsMetadata(
                model="model",
                requester_id="requester_id",
            ),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interactions", None, 1)


def test_detection_interactions_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "detection.interactions.create.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.detection.interactions.create(
            metadata=InteractionsMetadata(
                model="model",
                requester_id="requester_id",
            ),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interactions", None, 1)
