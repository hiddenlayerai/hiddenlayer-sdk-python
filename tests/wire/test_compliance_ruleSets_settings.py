import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    InternalServerError,
    NotFoundError,
    PreconditionFailedError,
    ServiceUnavailableError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_compliance_ruleSets_settings_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "compliance.rule_sets.settings.list_.0"
    client = get_client(test_id)
    client.compliance.rule_sets.settings.list()
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/settings", None, 1)


def test_compliance_ruleSets_settings_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.rule_sets.settings.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.rule_sets.settings.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/settings", None, 1)


def test_compliance_ruleSets_settings_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.rule_sets.settings.list_.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.rule_sets.settings.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/settings", None, 1)


def test_compliance_ruleSets_settings_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.rule_sets.settings.list_.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.rule_sets.settings.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/settings", None, 1)


def test_compliance_ruleSets_settings_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "compliance.rule_sets.settings.create.0"
    client = get_client(test_id)
    client.compliance.rule_sets.settings.create(
        id="00000000-0000-0000-0000-000000000000",
        settings_id="settings_id",
        settings={"key": "value"},
    )
    verify_request_count(
        test_id, "POST", "/compliance/v1/rule-sets/00000000-0000-0000-0000-000000000000/settings", None, 1
    )


def test_compliance_ruleSets_settings_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.rule_sets.settings.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.rule_sets.settings.create(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/rule-sets/id/settings", None, 1)


def test_compliance_ruleSets_settings_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "compliance.rule_sets.settings.create.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.compliance.rule_sets.settings.create(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/rule-sets/id/settings", None, 1)


def test_compliance_ruleSets_settings_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.rule_sets.settings.create.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.rule_sets.settings.create(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/rule-sets/id/settings", None, 1)


def test_compliance_ruleSets_settings_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.rule_sets.settings.create.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.rule_sets.settings.create(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/compliance/v1/rule-sets/id/settings", None, 1)


def test_compliance_ruleSets_settings_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "compliance.rule_sets.settings.get.0"
    client = get_client(test_id)
    client.compliance.rule_sets.settings.get(
        id="00000000-0000-0000-0000-000000000000",
        settings_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(
        test_id,
        "GET",
        "/compliance/v1/rule-sets/00000000-0000-0000-0000-000000000000/settings/00000000-0000-0000-0000-000000000000",
        None,
        1,
    )


def test_compliance_ruleSets_settings_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.rule_sets.settings.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.rule_sets.settings.get(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "compliance.rule_sets.settings.get.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.compliance.rule_sets.settings.get(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.rule_sets.settings.get.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.rule_sets.settings.get(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.rule_sets.settings.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.rule_sets.settings.get(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "compliance.rule_sets.settings.update.0"
    client = get_client(test_id)
    client.compliance.rule_sets.settings.update(
        id="00000000-0000-0000-0000-000000000000",
        settings_id="00000000-0000-0000-0000-000000000000",
        if_match='"7da7a728-f910-11e6-942a-68f728c1ba70"',
        settings={"key": "value"},
    )
    verify_request_count(
        test_id,
        "PUT",
        "/compliance/v1/rule-sets/00000000-0000-0000-0000-000000000000/settings/00000000-0000-0000-0000-000000000000",
        None,
        1,
    )


def test_compliance_ruleSets_settings_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.rule_sets.settings.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.rule_sets.settings.update(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "compliance.rule_sets.settings.update.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.compliance.rule_sets.settings.update(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_update_throws_precondition_failed_error() -> None:
    """Test update endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "compliance.rule_sets.settings.update.3"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.compliance.rule_sets.settings.update(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "compliance.rule_sets.settings.update.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.compliance.rule_sets.settings.update(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.rule_sets.settings.update.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.rule_sets.settings.update(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.rule_sets.settings.update.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.rule_sets.settings.update(
            id="id",
            settings_id="settings_id",
            settings={"settings": {"key": "value"}},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "compliance.rule_sets.settings.delete.0"
    client = get_client(test_id)
    client.compliance.rule_sets.settings.delete(
        id="00000000-0000-0000-0000-000000000000",
        settings_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(
        test_id,
        "DELETE",
        "/compliance/v1/rule-sets/00000000-0000-0000-0000-000000000000/settings/00000000-0000-0000-0000-000000000000",
        None,
        1,
    )


def test_compliance_ruleSets_settings_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "compliance.rule_sets.settings.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.compliance.rule_sets.settings.delete(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "compliance.rule_sets.settings.delete.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.compliance.rule_sets.settings.delete(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "compliance.rule_sets.settings.delete.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.compliance.rule_sets.settings.delete(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "compliance.rule_sets.settings.delete.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.compliance.rule_sets.settings.delete(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)


def test_compliance_ruleSets_settings_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "compliance.rule_sets.settings.delete.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.compliance.rule_sets.settings.delete(
            id="id",
            settings_id="settings_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/compliance/v1/rule-sets/id/settings/settings_id", None, 1)
