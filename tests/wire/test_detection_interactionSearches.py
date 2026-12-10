import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    DateRange,
    ForbiddenError,
    InteractionSearchFilters,
    InteractionSearchFiltersProvider,
    InternalServerError,
    NotFoundError,
    SearchExpressionFilter,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_detection_interactionSearches_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "detection.interaction_searches.create.0"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_free_text_search_with_sort_and_limit() -> None:
    """Test create endpoint (Free text search with sort and limit example) with WireMock"""
    test_id = "detection.interaction_searches.create.1"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="gpt-4",
        sort="-timestamp",
        limit=50,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_cel_expression_user_messages_from_open_ai() -> None:
    """Test create endpoint (CEL expression (user messages from OpenAI) example) with WireMock"""
    test_id = "detection.interaction_searches.create.2"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            expression=SearchExpressionFilter(
                schema_version="0.2.0",
                intent='message.role == "user" && metadata.provider == "openai"',
            ),
        ),
        limit=50,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_threat_level() -> None:
    """Test create endpoint (Filter by threat level example) with WireMock"""
    test_id = "detection.interaction_searches.create.3"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            threat_level=["HIGH", "CRITICAL"],
        ),
        limit=50,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_evaluation_action() -> None:
    """Test create endpoint (Filter by evaluation action example) with WireMock"""
    test_id = "detection.interaction_searches.create.4"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        sort="-timestamp",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_date_range() -> None:
    """Test create endpoint (Filter by date range example) with WireMock"""
    test_id = "detection.interaction_searches.create.5"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            date_range=DateRange(
                start_date=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
                end_date=datetime.datetime.fromisoformat("2024-01-31T23:59:59+00:00"),
            ),
        ),
        limit=100,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_combined_filters_with_cel_and_date_range() -> None:
    """Test create endpoint (Combined filters with CEL and date range example) with WireMock"""
    test_id = "detection.interaction_searches.create.6"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            date_range=DateRange(
                start_date=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
                end_date=datetime.datetime.fromisoformat("2024-01-31T23:59:59+00:00"),
            ),
            expression=SearchExpressionFilter(
                schema_version="0.2.0",
                intent='message.evaluation.action == "BLOCK" || message.evaluation.action == "REDACT"',
            ),
            threat_level=["HIGH", "CRITICAL"],
            provider=InteractionSearchFiltersProvider(
                eq="openai",
            ),
        ),
        sort="-timestamp",
        limit=100,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_message_role() -> None:
    """Test create endpoint (Filter by message role example) with WireMock"""
    test_id = "detection.interaction_searches.create.7"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            message_role=["USER", "SYSTEM"],
        ),
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_detection_rule_name() -> None:
    """Test create endpoint (Filter by detection rule name example) with WireMock"""
    test_id = "detection.interaction_searches.create.8"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            detection_name=["prompt_injection", "sensitive_pii_exposed"],
        ),
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_content_part_id() -> None:
    """Test create endpoint (Filter by content part ID example) with WireMock"""
    test_id = "detection.interaction_searches.create.9"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            content_id=["tool-call-1"],
        ),
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_protection_mode() -> None:
    """Test create endpoint (Filter by protection mode example) with WireMock"""
    test_id = "detection.interaction_searches.create.10"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            protection_mode=[
                "AS_CONFIGURED",
                "INTEGRATION_LIMITED_OBSERVE",
                "INTEGRATION_LIMITED_PROMOTE",
                "MONITOR_MODE",
            ],
        ),
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_filter_by_a_skill_used_with_an_unsafe_disposition() -> None:
    """Test create endpoint (Filter by a skill used with an unsafe disposition example) with WireMock"""
    test_id = "detection.interaction_searches.create.11"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        filters=InteractionSearchFilters(
            skill_asset_id=["3f1c2a7e-5b8d-4e2f-9a6c-1d2e3f4a5b6c"],
            skill_disposition=["UNSAFE"],
        ),
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_center_results_around_a_specific_message_id() -> None:
    """Test create endpoint (Center results around a specific message ID example) with WireMock"""
    test_id = "detection.interaction_searches.create.12"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        anchor_interaction_id="550e8400-e29b-41d4-a716-446655440000",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_from_basic_free_text_search() -> None:
    """Test create endpoint (Interactions from basic free-text search example) with WireMock"""
    test_id = "detection.interaction_searches.create.13"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_from_free_text_query_model_name() -> None:
    """Test create endpoint (Interactions from free-text query (model name) example) with WireMock"""
    test_id = "detection.interaction_searches.create.14"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_from_cel_expression_user_messages_open_ai() -> None:
    """Test create endpoint (Interactions from CEL expression (user messages, OpenAI) example) with WireMock"""
    test_id = "detection.interaction_searches.create.15"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_filtered_by_high_and_critical_threat_levels() -> None:
    """Test create endpoint (Interactions filtered by high and critical threat levels example) with WireMock"""
    test_id = "detection.interaction_searches.create.16"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_filtered_by_action_block_and_redact() -> None:
    """Test create endpoint (Interactions filtered by action (BLOCK and REDACT) example) with WireMock"""
    test_id = "detection.interaction_searches.create.17"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_filtered_by_date_range() -> None:
    """Test create endpoint (Interactions filtered by date range example) with WireMock"""
    test_id = "detection.interaction_searches.create.18"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_interactions_with_combined_filters_threat_action_date_range() -> None:
    """Test create endpoint (Interactions with combined filters (threat, action, date range) example) with WireMock"""
    test_id = "detection.interaction_searches.create.19"
    client = get_client(test_id)
    client.detection.interaction_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.interaction_searches.create.20"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.interaction_searches.create()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.interaction_searches.create.21"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.interaction_searches.create()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "detection.interaction_searches.create.22"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.detection.interaction_searches.create()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "detection.interaction_searches.create.23"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.detection.interaction_searches.create()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)


def test_detection_interactionSearches_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.interaction_searches.create.24"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.interaction_searches.create()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-searches", None, 1)
