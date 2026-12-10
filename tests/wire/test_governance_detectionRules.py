import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_detectionRules_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "governance.detection_rules.list_.0"
    client = get_client(test_id)
    client.governance.detection_rules.list(
        embed="expression,policies",
        page_size=50,
    )
    verify_request_count(
        test_id, "GET", "/governance/v2/detection-rules", {"embed": "expression,policies", "page_size": "50"}, 1
    )


def test_governance_detectionRules_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.detection_rules.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.detection_rules.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.detection_rules.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.detection_rules.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.detection_rules.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.detection_rules.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.detection_rules.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.detection_rules.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.detection_rules.list_.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.detection_rules.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.detection_rules.list_.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.detection_rules.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "governance.detection_rules.create.0"
    client = get_client(test_id)
    client.governance.detection_rules.create(
        name="name",
        expression="expression",
        content_schema_id="urn:threatdr:schema:runtime-security:session:0.6.0",
        risk_level="LOW",
    )
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.detection_rules.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.detection_rules.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.detection_rules.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "governance.detection_rules.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.detection_rules.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.detection_rules.create.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.detection_rules.create.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.detection_rules.create(
            name="x",
            expression="x",
            content_schema_id="x",
            risk_level="LOW",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/detection-rules", None, 1)


def test_governance_detectionRules_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "governance.detection_rules.get.0"
    client = get_client(test_id)
    client.governance.detection_rules.get(
        detection_rule_id="detection_rule_id",
        embed="expression,policies",
    )
    verify_request_count(
        test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", {"embed": "expression,policies"}, 1
    )


def test_governance_detectionRules_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.detection_rules.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.detection_rules.get(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.detection_rules.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.detection_rules.get(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.detection_rules.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.detection_rules.get(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.detection_rules.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.detection_rules.get(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.detection_rules.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.detection_rules.get(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.detection_rules.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.detection_rules.get(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "governance.detection_rules.update.0"
    client = get_client(test_id)
    client.governance.detection_rules.update(
        detection_rule_id="detection_rule_id",
    )
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.detection_rules.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.detection_rules.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.detection_rules.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.detection_rules.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "governance.detection_rules.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.detection_rules.update.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.detection_rules.update.7"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.detection_rules.update.8"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.detection_rules.update(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "governance.detection_rules.delete.0"
    client = get_client(test_id)
    client.governance.detection_rules.delete(
        detection_rule_id="detection_rule_id",
    )
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.detection_rules.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.detection_rules.delete(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.detection_rules.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.detection_rules.delete(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.detection_rules.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.detection_rules.delete(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.detection_rules.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.detection_rules.delete(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.detection_rules.delete.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.detection_rules.delete(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)


def test_governance_detectionRules_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.detection_rules.delete.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.detection_rules.delete(
            detection_rule_id="detection_rule_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/detection-rules/detection_rule_id", None, 1)
