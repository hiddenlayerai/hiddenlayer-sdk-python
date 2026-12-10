import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    DateRange,
    ForbiddenError,
    InternalServerError,
    SearchExpressionFilter,
    SessionSearchFilters,
    SessionSearchFiltersHighestThreatLevel,
    SessionSearchFiltersProvider,
    SessionSearchFiltersSkillAssetId,
    SessionSearchFiltersSkillDisposition,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_detection_sessionSearches_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "detection.session_searches.create.0"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_cel_expression_sessions_with_user_messages_from_open_ai() -> None:
    """Test create endpoint (CEL expression (sessions with user messages from OpenAI) example) with WireMock"""
    test_id = "detection.session_searches.create.1"
    client = get_client(test_id)
    client.detection.session_searches.create(
        filters=SessionSearchFilters(
            expression=SearchExpressionFilter(
                schema_version="0.2.0",
                intent='message.role == "user" && metadata.provider == "openai"',
            ),
        ),
        limit=50,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_filter_by_threat_level() -> None:
    """Test create endpoint (Filter by threat level example) with WireMock"""
    test_id = "detection.session_searches.create.2"
    client = get_client(test_id)
    client.detection.session_searches.create(
        filters=SessionSearchFilters(
            highest_threat_level=SessionSearchFiltersHighestThreatLevel(
                in_=["HIGH", "CRITICAL"],
            ),
        ),
        limit=50,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_combined_filters_with_date_range() -> None:
    """Test create endpoint (Combined filters with date range example) with WireMock"""
    test_id = "detection.session_searches.create.3"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="gpt-4",
        filters=SessionSearchFilters(
            highest_threat_level=SessionSearchFiltersHighestThreatLevel(
                in_=["MEDIUM", "HIGH", "CRITICAL"],
            ),
            latest_interaction_at=DateRange(
                start_date=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
                end_date=datetime.datetime.fromisoformat("2024-01-31T23:59:59+00:00"),
            ),
            provider=SessionSearchFiltersProvider(
                eq="openai",
            ),
        ),
        sort="-latest_interaction_at",
        limit=100,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_filter_by_a_skill_used_with_an_unsafe_disposition() -> None:
    """Test create endpoint (Filter by a skill used with an unsafe disposition example) with WireMock"""
    test_id = "detection.session_searches.create.4"
    client = get_client(test_id)
    client.detection.session_searches.create(
        filters=SessionSearchFilters(
            skill_asset_id=SessionSearchFiltersSkillAssetId(
                in_=["3f1c2a7e-5b8d-4e2f-9a6c-1d2e3f4a5b6c"],
            ),
            skill_disposition=SessionSearchFiltersSkillDisposition(
                in_=["UNSAFE"],
            ),
        ),
        limit=50,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_sessions_from_basic_free_text_search() -> None:
    """Test create endpoint (Sessions from basic free-text search example) with WireMock"""
    test_id = "detection.session_searches.create.5"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_sessions_filtered_by_high_and_critical_threat_levels() -> None:
    """Test create endpoint (Sessions filtered by high and critical threat levels example) with WireMock"""
    test_id = "detection.session_searches.create.6"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_sessions_filtered_by_date_range() -> None:
    """Test create endpoint (Sessions filtered by date range example) with WireMock"""
    test_id = "detection.session_searches.create.7"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_sessions_filtered_by_provider_e_g_open_ai() -> None:
    """Test create endpoint (Sessions filtered by provider (e.g. OpenAI) example) with WireMock"""
    test_id = "detection.session_searches.create.8"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_sessions_with_combined_filters_threat_level_action_date_range() -> None:
    """Test create endpoint (Sessions with combined filters (threat level, action, date range) example) with WireMock"""
    test_id = "detection.session_searches.create.9"
    client = get_client(test_id)
    client.detection.session_searches.create(
        q="user@example.com",
        limit=25,
    )
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.session_searches.create.10"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.session_searches.create()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.session_searches.create.11"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.session_searches.create()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "detection.session_searches.create.12"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.detection.session_searches.create()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)


def test_detection_sessionSearches_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.session_searches.create.13"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.session_searches.create()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/session-searches", None, 1)
