import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    ThreatModelingSystem,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_evaluations_threatModeling_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "evaluations.threat_modeling.list_.0"
    client = get_client(test_id)
    client.evaluations.threat_modeling.list()
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.threat_modeling.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.threat_modeling.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.threat_modeling.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.threat_modeling.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.threat_modeling.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.threat_modeling.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "evaluations.threat_modeling.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.evaluations.threat_modeling.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "evaluations.threat_modeling.create.0"
    client = get_client(test_id)
    client.evaluations.threat_modeling.create(
        name="name",
        systems=[
            ThreatModelingSystem(
                name="name",
                description="description",
                system_prompt="system_prompt",
                tools="tools",
                model="model",
                is_internet_facing=True,
                is_handling_sensitive_data=True,
                is_using_memory=True,
                is_using_mcp=True,
                has_authentication=True,
                has_role_based_access_control=True,
                has_input_output_validation=True,
            )
        ],
    )
    verify_request_count(test_id, "POST", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.threat_modeling.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.threat_modeling.create(
            name="x",
            systems=[
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.threat_modeling.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.threat_modeling.create(
            name="x",
            systems=[
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.threat_modeling.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.threat_modeling.create(
            name="x",
            systems=[
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.threat_modeling.create.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.threat_modeling.create(
            name="x",
            systems=[
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
                ThreatModelingSystem(
                    name="name",
                    description="description",
                    system_prompt="system_prompt",
                    tools="tools",
                    model="model",
                    is_internet_facing=True,
                    is_handling_sensitive_data=True,
                    is_using_memory=True,
                    is_using_mcp=True,
                    has_authentication=True,
                    has_role_based_access_control=True,
                    has_input_output_validation=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/evaluations/v1/threat-modeling", None, 1)


def test_evaluations_threatModeling_status() -> None:
    """Test status endpoint with WireMock"""
    test_id = "evaluations.threat_modeling.status.0"
    client = get_client(test_id)
    client.evaluations.threat_modeling.status(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id/status", None, 1)


def test_evaluations_threatModeling_status_throws_unauthorized_error() -> None:
    """Test status endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.threat_modeling.status.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.threat_modeling.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id/status", None, 1)


def test_evaluations_threatModeling_status_throws_forbidden_error() -> None:
    """Test status endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.threat_modeling.status.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.threat_modeling.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id/status", None, 1)


def test_evaluations_threatModeling_status_throws_not_found_error() -> None:
    """Test status endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.threat_modeling.status.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.threat_modeling.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id/status", None, 1)


def test_evaluations_threatModeling_status_throws_unprocessable_entity_error() -> None:
    """Test status endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.threat_modeling.status.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.threat_modeling.status(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id/status", None, 1)


def test_evaluations_threatModeling_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "evaluations.threat_modeling.get.0"
    client = get_client(test_id)
    client.evaluations.threat_modeling.get(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "evaluations.threat_modeling.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.evaluations.threat_modeling.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.threat_modeling.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.threat_modeling.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.threat_modeling.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.threat_modeling.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.threat_modeling.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.threat_modeling.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.threat_modeling.get.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.threat_modeling.get(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "evaluations.threat_modeling.delete.0"
    client = get_client(test_id)
    client.evaluations.threat_modeling.delete(
        workflow_id="workflow_id",
    )
    verify_request_count(test_id, "DELETE", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "evaluations.threat_modeling.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.evaluations.threat_modeling.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "evaluations.threat_modeling.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.evaluations.threat_modeling.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "evaluations.threat_modeling.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.evaluations.threat_modeling.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/threat-modeling/workflow_id", None, 1)


def test_evaluations_threatModeling_delete_throws_unprocessable_entity_error() -> None:
    """Test delete endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "evaluations.threat_modeling.delete.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.evaluations.threat_modeling.delete(
            workflow_id="workflow_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/evaluations/v1/threat-modeling/workflow_id", None, 1)
