import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import NotFoundError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_modelIntel_file_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "model_intel.file.get.0"
    client = get_client(test_id)
    client.model_intel.file.get(
        sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        page_size=50,
    )
    verify_request_count(
        test_id,
        "GET",
        "/model-intel/v1/file/e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        {"page_size": "50"},
        1,
    )


def test_modelIntel_file_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "model_intel.file.get.1"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.model_intel.file.get(
            sha256="sha256",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/model-intel/v1/file/sha256", None, 1)


def test_modelIntel_file_metadata() -> None:
    """Test metadata endpoint with WireMock"""
    test_id = "model_intel.file.metadata.0"
    client = get_client(test_id)
    client.model_intel.file.metadata(
        sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    )
    verify_request_count(
        test_id,
        "GET",
        "/model-intel/v1/file/e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855/metadata",
        None,
        1,
    )


def test_modelIntel_file_metadata_throws_not_found_error() -> None:
    """Test metadata endpoint error response (NotFoundError) with WireMock"""
    test_id = "model_intel.file.metadata.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.model_intel.file.metadata(
            sha256="sha256",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/model-intel/v1/file/sha256/metadata", None, 1)


def test_modelIntel_file_metadata_throws_unprocessable_entity_error() -> None:
    """Test metadata endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "model_intel.file.metadata.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.model_intel.file.metadata(
            sha256="sha256",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/model-intel/v1/file/sha256/metadata", None, 1)
