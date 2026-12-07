import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_models_cards_list_v3() -> None:
    """Test list_v3 endpoint with WireMock"""
    test_id = "models.cards.list_v3.0"
    client = get_client(test_id)
    client.models.cards.list_v3(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/models/v3/cards", {"limit": "50"}, 1)


def test_models_cards_list_v3_throws_bad_request_error() -> None:
    """Test list_v3 endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.cards.list_v3.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.cards.list_v3()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/models/v3/cards", None, 1)


def test_models_cards_list_v3_throws_unprocessable_entity_error() -> None:
    """Test list_v3 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "models.cards.list_v3.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.models.cards.list_v3()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/models/v3/cards", None, 1)


def test_models_cards_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "models.cards.list_.0"
    client = get_client(test_id)
    client.models.cards.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/models/v4/cards", {"limit": "50"}, 1)


def test_models_cards_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.cards.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.cards.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/models/v4/cards", None, 1)


def test_models_cards_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "models.cards.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.models.cards.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/models/v4/cards", None, 1)


def test_models_cards_suggestions() -> None:
    """Test suggestions endpoint with WireMock"""
    test_id = "models.cards.suggestions.0"
    client = get_client(test_id)
    client.models.cards.suggestions(
        q="tes",
    )
    verify_request_count(test_id, "GET", "/models/v3/cards/suggestions", {"q": "tes"}, 1)


def test_models_cards_suggestions_throws_bad_request_error() -> None:
    """Test suggestions endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.cards.suggestions.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.cards.suggestions(
            q="foo",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/models/v3/cards/suggestions", {"q": "foo"}, 1)


def test_models_cards_suggestions_throws_unprocessable_entity_error() -> None:
    """Test suggestions endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "models.cards.suggestions.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.models.cards.suggestions(
            q="foo",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/models/v3/cards/suggestions", {"q": "foo"}, 1)
