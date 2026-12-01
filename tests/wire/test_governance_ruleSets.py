import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    Condition,
    ConflictError,
    InternalServerError,
    NotFoundError,
    Rule,
    ServiceUnavailableError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_ruleSets_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "governance.rule_sets.list_.0"
    client = get_client(test_id)
    client.governance.rule_sets.list(
        page_size=50,
    )
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets", {"page_size": "50"}, 1)


def test_governance_ruleSets_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.rule_sets.list_.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.rule_sets.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.list_.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.list_.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "governance.rule_sets.create.0"
    client = get_client(test_id)
    client.governance.rule_sets.create(
        display_name="License policy",
        rules=[
            Rule(
                display_name="Allow MIT licensed models",
                is_compliant_when_conditions_met=True,
                conditions=[
                    Condition(
                        field="license",
                        condition_operator="equals",
                        field_value="mit",
                    )
                ],
            )
        ],
    )
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_match_every_detection_severity_level() -> None:
    """Test create endpoint (Match every detection severity level example) with WireMock"""
    test_id = "governance.rule_sets.create.1"
    client = get_client(test_id)
    client.governance.rule_sets.create(
        display_name="Severity policy",
        rules=[
            Rule(
                display_name="Flag detections at any severity",
                is_compliant_when_conditions_met=False,
                conditions=[
                    Condition(
                        field="severity",
                        condition_operator="any_of",
                        field_values=["low", "medium", "high", "critical"],
                    )
                ],
            )
        ],
    )
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_match_any_supported_threat_type_when_threat_types_are_enabled() -> None:
    """Test create endpoint (Match any supported threat type when threat types are enabled example) with WireMock"""
    test_id = "governance.rule_sets.create.2"
    client = get_client(test_id)
    client.governance.rule_sets.create(
        display_name="Threat type policy",
        rules=[
            Rule(
                display_name="Flag all threat types",
                is_compliant_when_conditions_met=False,
                conditions=[
                    Condition(
                        field="threat_type",
                        condition_operator="any_of",
                        field_values=["malicious", "suspicious", "vulnerable", "advisory", "unclassified"],
                    )
                ],
            )
        ],
    )
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_allow_files_without_malicious_or_suspicious_findings() -> None:
    """Test create endpoint (Allow files without malicious or suspicious findings example) with WireMock"""
    test_id = "governance.rule_sets.create.3"
    client = get_client(test_id)
    client.governance.rule_sets.create(
        display_name="Threat type exclusion policy",
        rules=[
            Rule(
                display_name="Allow other threat types",
                is_compliant_when_conditions_met=True,
                conditions=[
                    Condition(
                        field="threat_type",
                        condition_operator="none_of",
                        field_values=["malicious", "suspicious"],
                    )
                ],
            )
        ],
    )
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.rule_sets.create.4"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.rule_sets.create(
            display_name="display_name",
            rules=[
                Rule(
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
                ),
                Rule(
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
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "governance.rule_sets.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.governance.rule_sets.create(
            display_name="display_name",
            rules=[
                Rule(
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
                ),
                Rule(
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
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.rule_sets.create.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.rule_sets.create(
            display_name="display_name",
            rules=[
                Rule(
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
                ),
                Rule(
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
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.create.7"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.create(
            display_name="display_name",
            rules=[
                Rule(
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
                ),
                Rule(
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
                ),
            ],
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.create.8"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.create(
            display_name="display_name",
            rules=[
                Rule(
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
                ),
                Rule(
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
                ),
            ],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v1/rule-sets", None, 1)


def test_governance_ruleSets_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "governance.rule_sets.get.0"
    client = get_client(test_id)
    client.governance.rule_sets.get(
        rule_set_id="rule_set_id",
    )
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.rule_sets.get.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.rule_sets.get(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.rule_sets.get.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.rule_sets.get(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.get.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.get(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.get(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "governance.rule_sets.delete.0"
    client = get_client(test_id)
    client.governance.rule_sets.delete(
        rule_set_id="rule_set_id",
    )
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.rule_sets.delete.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.rule_sets.delete(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.rule_sets.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.rule_sets.delete(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.rule_sets.delete.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.rule_sets.delete(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id", None, 1)


def test_governance_ruleSets_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.rule_sets.delete.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.rule_sets.delete(
            rule_set_id="rule_set_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v1/rule-sets/rule_set_id", None, 1)
