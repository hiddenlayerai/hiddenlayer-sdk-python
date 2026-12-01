from .conftest import get_client, verify_request_count


def test_oauth2_token() -> None:
    """Test token endpoint with WireMock"""
    test_id = "oauth2.token.0"
    client = get_client(test_id)
    client.oauth2.token(
        grant_type="client_credentials",
    )
    verify_request_count(test_id, "POST", "/oauth2/token", None, 1)
