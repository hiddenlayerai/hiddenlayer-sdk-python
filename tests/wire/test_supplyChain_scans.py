import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ForbiddenError, NotFoundError, UnsupportedMediaTypeError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_supplyChain_scans_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "supply_chain.scans.get.0"
    client = get_client(test_id)
    client.supply_chain.scans.get(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/00000000-0000-0000-0000-000000000000", None, 1)


def test_supplyChain_scans_get_cyclone_dx_aibom_with_threat_types() -> None:
    """Test get endpoint (CycloneDX AIBOM with threat types example) with WireMock"""
    test_id = "supply_chain.scans.get.1"
    client = get_client(test_id)
    client.supply_chain.scans.get(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/00000000-0000-0000-0000-000000000000", None, 1)


def test_supplyChain_scans_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "supply_chain.scans.get.2"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.supply_chain.scans.get(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/scan_id", None, 1)


def test_supplyChain_scans_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "supply_chain.scans.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.supply_chain.scans.get(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/scan_id", None, 1)


def test_supplyChain_scans_get_throws_unsupported_media_type_error() -> None:
    """Test get endpoint error response (UnsupportedMediaTypeError) with WireMock"""
    test_id = "supply_chain.scans.get.4"
    client = get_client(test_id)
    with pytest.raises(UnsupportedMediaTypeError) as exc_info:
        client.supply_chain.scans.get(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 415
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/scan_id", None, 1)


def test_supplyChain_scans_guidance() -> None:
    """Test guidance endpoint with WireMock"""
    test_id = "supply_chain.scans.guidance.0"
    client = get_client(test_id)
    client.supply_chain.scans.guidance(
        scan_id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(
        test_id, "GET", "/supply-chain/v3/scans/00000000-0000-0000-0000-000000000000/guidance", None, 1
    )


def test_supplyChain_scans_guidance_throws_bad_request_error() -> None:
    """Test guidance endpoint error response (BadRequestError) with WireMock"""
    test_id = "supply_chain.scans.guidance.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.supply_chain.scans.guidance(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/scan_id/guidance", None, 1)


def test_supplyChain_scans_guidance_throws_forbidden_error() -> None:
    """Test guidance endpoint error response (ForbiddenError) with WireMock"""
    test_id = "supply_chain.scans.guidance.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.supply_chain.scans.guidance(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/scan_id/guidance", None, 1)


def test_supplyChain_scans_guidance_throws_not_found_error() -> None:
    """Test guidance endpoint error response (NotFoundError) with WireMock"""
    test_id = "supply_chain.scans.guidance.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.supply_chain.scans.guidance(
            scan_id="scan_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supply-chain/v3/scans/scan_id/guidance", None, 1)
