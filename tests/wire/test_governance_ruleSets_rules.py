import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    Condition,
    InternalServerError,
    NotFoundError,
    ServiceUnavailableError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_ruleSets_rules_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "governance.rule_sets.rules.create.0"
    client = get_client(test_id)
    client.governance.rule_sets.rules.create(
        rule_set_id="rule_set_id",
        is_compliant_when_conditions_met=True,
        conditions=[
            Condition(
                field="field",
                condition_operator="equals",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets/rule_set_id/rules", None, 1)


def test_governance_ruleSets_rules_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.rule_sets.rules.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.rule_sets.rules.create(
            rule_set_id="rule_set_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets/rule_set_id/rules", None, 1)


def test_governance_ruleSets_rules_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.rule_sets.rules.create.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.rule_sets.rules.create(
            rule_set_id="rule_set_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets/rule_set_id/rules", None, 1)


def test_governance_ruleSets_rules_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.rule_sets.rules.create.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.rule_sets.rules.create(
            rule_set_id="rule_set_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets/rule_set_id/rules", None, 1)


def test_governance_ruleSets_rules_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.rules.create.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.rules.create(
            rule_set_id="rule_set_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets/rule_set_id/rules", None, 1)


def test_governance_ruleSets_rules_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.rules.create.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.rules.create(
            rule_set_id="rule_set_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets/rule_set_id/rules", None, 1)


def test_governance_ruleSets_rules_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "governance.rule_sets.rules.update.0"
    client = get_client(test_id)
    client.governance.rule_sets.rules.update(
        rule_set_id="rule_set_id",
        rule_id="rule_id",
        is_compliant_when_conditions_met=True,
        conditions=[
            Condition(
                field="field",
                condition_operator="equals",
            )
        ],
    )
    verify_request_count(test_id, "PUT", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.rule_sets.rules.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.rule_sets.rules.update(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.rule_sets.rules.update.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.rule_sets.rules.update(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.rule_sets.rules.update.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.rule_sets.rules.update(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.rules.update.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.rules.update(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.rules.update.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.rules.update(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
                Condition(
                    field="field",
                    condition_operator="equals",
                ),
            ],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "governance.rule_sets.rules.delete.0"
    client = get_client(test_id)
    client.governance.rule_sets.rules.delete(
        rule_set_id="rule_set_id",
        rule_id="rule_id",
    )
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.rule_sets.rules.delete.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.rule_sets.rules.delete(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.rule_sets.rules.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.rule_sets.rules.delete(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.rules.delete.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.rules.delete(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)


def test_governance_ruleSets_rules_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.rules.delete.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.rules.delete(
            rule_set_id="rule_set_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id/rules/rule_id", None, 1)
