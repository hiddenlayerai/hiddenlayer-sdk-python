import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, NotFoundError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_models_policyCompliance_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "models.policy_compliance.update.0"
    client = get_client(test_id)
    client.models.policy_compliance.update(
        model_id="model_id",
        compliant=True,
    )
    verify_request_count(test_id, "PUT", "/models/v4/model_id/policy-compliance", None, 1)


def test_models_policyCompliance_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "models.policy_compliance.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.models.policy_compliance.update(
            model_id="model_id",
            compliant=True,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/models/v4/model_id/policy-compliance", None, 1)


def test_models_policyCompliance_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.policy_compliance.update.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.policy_compliance.update(
            model_id="model_id",
            compliant=True,
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/models/v4/model_id/policy-compliance", None, 1)


def test_models_policyCompliance_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "models.policy_compliance.delete.0"
    client = get_client(test_id)
    client.models.policy_compliance.delete(
        model_id="model_id",
    )
    verify_request_count(test_id, "DELETE", "/models/v4/model_id/policy-compliance", None, 1)


def test_models_policyCompliance_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "models.policy_compliance.delete.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.models.policy_compliance.delete(
            model_id="model_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/models/v4/model_id/policy-compliance", None, 1)
