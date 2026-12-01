import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import InteractionsMetadata, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_interactions_analyze() -> None:
    """Test analyze endpoint with WireMock"""
    test_id = "interactions.analyze.0"
    client = get_client(test_id)
    client.interactions.analyze(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionsMetadata(
            model="gpt-5",
            requester_id="user-1234",
            provider="openai",
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v1/interactions", None, 1)


def test_interactions_analyze_throws_unprocessable_entity_error() -> None:
    """Test analyze endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "interactions.analyze.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.interactions.analyze(
            metadata=InteractionsMetadata(
                model="model",
                requester_id="requester_id",
            ),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v1/interactions", None, 1)
