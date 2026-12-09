import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    PolicyPackWriteRequestSettingsItem,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_governance_policyPacks_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "governance.policy_packs.list_.0"
    client = get_client(test_id)
    client.governance.policy_packs.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs", {"limit": "50"}, 1)


def test_governance_policyPacks_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.policy_packs.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.policy_packs.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.policy_packs.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.policy_packs.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.policy_packs.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.policy_packs.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.policy_packs.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.policy_packs.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.policy_packs.list_.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.policy_packs.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "governance.policy_packs.create.0"
    client = get_client(test_id)
    client.governance.policy_packs.create(
        name="name",
        settings=[
            PolicyPackWriteRequestSettingsItem(
                settings_id="settings_id",
                settings={"key": "value"},
            )
        ],
    )
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.policy_packs.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.policy_packs.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.policy_packs.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "governance.policy_packs.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.policy_packs.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.policy_packs.create.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.policy_packs.create.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.policy_packs.create(
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs", None, 1)


def test_governance_policyPacks_recommendations() -> None:
    """Test recommendations endpoint with WireMock"""
    test_id = "governance.policy_packs.recommendations.0"
    client = get_client(test_id)
    client.governance.policy_packs.recommendations(
        application_type="GENERAL",
    )
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_recommendations_throws_bad_request_error() -> None:
    """Test recommendations endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.policy_packs.recommendations.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.policy_packs.recommendations(
            application_type="GENERAL",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_recommendations_throws_unauthorized_error() -> None:
    """Test recommendations endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.policy_packs.recommendations.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.policy_packs.recommendations(
            application_type="GENERAL",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_recommendations_throws_forbidden_error() -> None:
    """Test recommendations endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.policy_packs.recommendations.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.policy_packs.recommendations(
            application_type="GENERAL",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_recommendations_throws_unprocessable_entity_error() -> None:
    """Test recommendations endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.policy_packs.recommendations.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.policy_packs.recommendations(
            application_type="GENERAL",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_recommendations_throws_internal_server_error() -> None:
    """Test recommendations endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.policy_packs.recommendations.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.policy_packs.recommendations(
            application_type="GENERAL",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_recommendations_throws_service_unavailable_error() -> None:
    """Test recommendations endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.policy_packs.recommendations.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.policy_packs.recommendations(
            application_type="GENERAL",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/governance/v2/policy-packs/recommendations", None, 1)


def test_governance_policyPacks_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "governance.policy_packs.get.0"
    client = get_client(test_id)
    client.governance.policy_packs.get(
        policy_pack_id="policy_pack_id",
    )
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.policy_packs.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.policy_packs.get(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.policy_packs.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.policy_packs.get(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.policy_packs.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.policy_packs.get(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.policy_packs.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.policy_packs.get(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.policy_packs.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.policy_packs.get(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.policy_packs.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.policy_packs.get(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "governance.policy_packs.update.0"
    client = get_client(test_id)
    client.governance.policy_packs.update(
        policy_pack_id="policy_pack_id",
        name="name",
        settings=[
            PolicyPackWriteRequestSettingsItem(
                settings_id="settings_id",
                settings={"key": "value"},
            )
        ],
    )
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.policy_packs.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.policy_packs.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.policy_packs.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.policy_packs.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "governance.policy_packs.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "governance.policy_packs.update.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.policy_packs.update.7"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.policy_packs.update.8"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.policy_packs.update(
            policy_pack_id="policy_pack_id",
            name="x",
            settings=[
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
                PolicyPackWriteRequestSettingsItem(
                    settings_id="settings_id",
                    settings={"settings": {"key": "value"}},
                ),
            ],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "governance.policy_packs.delete.0"
    client = get_client(test_id)
    client.governance.policy_packs.delete(
        policy_pack_id="policy_pack_id",
    )
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "governance.policy_packs.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "governance.policy_packs.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "governance.policy_packs.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "governance.policy_packs.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "governance.policy_packs.delete.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "governance.policy_packs.delete.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)


def test_governance_policyPacks_delete_throws_service_unavailable_error() -> None:
    """Test delete endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "governance.policy_packs.delete.7"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.governance.policy_packs.delete(
            policy_pack_id="policy_pack_id",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/governance/v2/policy-packs/policy_pack_id", None, 1)
