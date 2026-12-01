import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, InternalServerError, NotFoundError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_assetInventory_assets_list_v1() -> None:
    """Test list_v1 endpoint with WireMock"""
    test_id = "asset_inventory.assets.list_v1.0"
    client = get_client(test_id)
    client.asset_inventory.assets.list_v1(
        sort="+discovered_at",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets", {"sort": "+discovered_at"}, 1)


def test_assetInventory_assets_list_v1_throws_unprocessable_entity_error() -> None:
    """Test list_v1 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.list_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.list_v1()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets", None, 1)


def test_assetInventory_assets_get_v1() -> None:
    """Test get_v1 endpoint with WireMock"""
    test_id = "asset_inventory.assets.get_v1.0"
    client = get_client(test_id)
    client.asset_inventory.assets.get_v1(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id", None, 1)


def test_assetInventory_assets_get_v1_throws_not_found_error() -> None:
    """Test get_v1 endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.get_v1.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.get_v1(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id", None, 1)


def test_assetInventory_assets_graph() -> None:
    """Test graph endpoint with WireMock"""
    test_id = "asset_inventory.assets.graph.0"
    client = get_client(test_id)
    client.asset_inventory.assets.graph(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/graph", None, 1)


def test_assetInventory_assets_graph_throws_not_found_error() -> None:
    """Test graph endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.graph.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/graph", None, 1)


def test_assetInventory_assets_graph_throws_unprocessable_entity_error() -> None:
    """Test graph endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.graph.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/graph", None, 1)


def test_assetInventory_assets_filters_v1() -> None:
    """Test filters_v1 endpoint with WireMock"""
    test_id = "asset_inventory.assets.filters_v1.0"
    client = get_client(test_id)
    client.asset_inventory.assets.filters_v1()
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/filters", None, 1)


def test_assetInventory_assets_tags_v1() -> None:
    """Test tags_v1 endpoint with WireMock"""
    test_id = "asset_inventory.assets.tags_v1.0"
    client = get_client(test_id)
    client.asset_inventory.assets.tags_v1(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_tags_v1_throws_unauthorized_error() -> None:
    """Test tags_v1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.tags_v1.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.tags_v1(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_tags_v1_throws_forbidden_error() -> None:
    """Test tags_v1 endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.tags_v1.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.tags_v1(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_tags_v1_throws_not_found_error() -> None:
    """Test tags_v1 endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.tags_v1.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.tags_v1(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v1/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "asset_inventory.assets.list_.0"
    client = get_client(test_id)
    client.asset_inventory.assets.list(
        page_size=50,
        sort="-created_at",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets", {"page_size": "50", "sort": "-created_at"}, 1)


def test_assetInventory_assets_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets", None, 1)


def test_assetInventory_assets_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets", None, 1)


def test_assetInventory_assets_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets", None, 1)


def test_assetInventory_assets_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets", None, 1)


def test_assetInventory_assets_suggestions() -> None:
    """Test suggestions endpoint with WireMock"""
    test_id = "asset_inventory.assets.suggestions.0"
    client = get_client(test_id)
    client.asset_inventory.assets.suggestions(
        q="q",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/suggestions", {"q": "q"}, 1)


def test_assetInventory_assets_suggestions_throws_unauthorized_error() -> None:
    """Test suggestions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.suggestions.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.suggestions(
            q="foo",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/suggestions", {"q": "foo"}, 1)


def test_assetInventory_assets_suggestions_throws_forbidden_error() -> None:
    """Test suggestions endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.suggestions.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.suggestions(
            q="foo",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/suggestions", {"q": "foo"}, 1)


def test_assetInventory_assets_suggestions_throws_unprocessable_entity_error() -> None:
    """Test suggestions endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.suggestions.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.suggestions(
            q="foo",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/suggestions", {"q": "foo"}, 1)


def test_assetInventory_assets_suggestions_throws_internal_server_error() -> None:
    """Test suggestions endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.suggestions.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.suggestions(
            q="foo",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/suggestions", {"q": "foo"}, 1)


def test_assetInventory_assets_filters() -> None:
    """Test filters endpoint with WireMock"""
    test_id = "asset_inventory.assets.filters.0"
    client = get_client(test_id)
    client.asset_inventory.assets.filters()
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/filters", None, 1)


def test_assetInventory_assets_filters_scoped_to_the_discovery_service_adds_its_attribute_facets() -> None:
    """Test filters endpoint (Scoped to the discovery service — adds its attribute facets example) with WireMock"""
    test_id = "asset_inventory.assets.filters.1"
    client = get_client(test_id)
    client.asset_inventory.assets.filters()
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/filters", None, 1)


def test_assetInventory_assets_filters_throws_unauthorized_error() -> None:
    """Test filters endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.filters.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.filters()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/filters", None, 1)


def test_assetInventory_assets_filters_throws_forbidden_error() -> None:
    """Test filters endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.filters.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.filters()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/filters", None, 1)


def test_assetInventory_assets_filters_throws_unprocessable_entity_error() -> None:
    """Test filters endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.filters.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.filters()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/filters", None, 1)


def test_assetInventory_assets_filters_throws_internal_server_error() -> None:
    """Test filters endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.filters.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.filters()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/filters", None, 1)


def test_assetInventory_assets_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "asset_inventory.assets.get.0"
    client = get_client(test_id)
    client.asset_inventory.assets.get(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id", None, 1)


def test_assetInventory_assets_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.get(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id", None, 1)


def test_assetInventory_assets_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.get(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id", None, 1)


def test_assetInventory_assets_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.get(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id", None, 1)


def test_assetInventory_assets_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.get(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id", None, 1)


def test_assetInventory_assets_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.get(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id", None, 1)


def test_assetInventory_assets_discovered_graph() -> None:
    """Test discovered_graph endpoint with WireMock"""
    test_id = "asset_inventory.assets.discovered_graph.0"
    client = get_client(test_id)
    client.asset_inventory.assets.discovered_graph(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/discovered-graph", None, 1)


def test_assetInventory_assets_discovered_graph_throws_unauthorized_error() -> None:
    """Test discovered_graph endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.discovered_graph.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.discovered_graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/discovered-graph", None, 1)


def test_assetInventory_assets_discovered_graph_throws_forbidden_error() -> None:
    """Test discovered_graph endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.discovered_graph.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.discovered_graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/discovered-graph", None, 1)


def test_assetInventory_assets_discovered_graph_throws_not_found_error() -> None:
    """Test discovered_graph endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.discovered_graph.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.discovered_graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/discovered-graph", None, 1)


def test_assetInventory_assets_discovered_graph_throws_unprocessable_entity_error() -> None:
    """Test discovered_graph endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "asset_inventory.assets.discovered_graph.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.asset_inventory.assets.discovered_graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/discovered-graph", None, 1)


def test_assetInventory_assets_discovered_graph_throws_internal_server_error() -> None:
    """Test discovered_graph endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_inventory.assets.discovered_graph.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.asset_inventory.assets.discovered_graph(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/discovered-graph", None, 1)


def test_assetInventory_assets_tags() -> None:
    """Test tags endpoint with WireMock"""
    test_id = "asset_inventory.assets.tags.0"
    client = get_client(test_id)
    client.asset_inventory.assets.tags(
        asset_id="asset_id",
    )
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_tags_throws_unauthorized_error() -> None:
    """Test tags endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_inventory.assets.tags.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.asset_inventory.assets.tags(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_tags_throws_forbidden_error() -> None:
    """Test tags endpoint error response (ForbiddenError) with WireMock"""
    test_id = "asset_inventory.assets.tags.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.asset_inventory.assets.tags(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/tags", None, 1)


def test_assetInventory_assets_tags_throws_not_found_error() -> None:
    """Test tags endpoint error response (NotFoundError) with WireMock"""
    test_id = "asset_inventory.assets.tags.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.asset_inventory.assets.tags(
            asset_id="asset_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/asset-inventory/v2/assets/asset_id/tags", None, 1)
