from .conftest import get_client, verify_request_count


def test_promptAnalyzer_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "prompt_analyzer.create.0"
    client = get_client(test_id)
    client.prompt_analyzer.create(
        hl_project_id="internal-search-chatbot",
        prompt="Hello World",
        output="Hello, how can I help you today?",
        model="mistral-tiny",
    )
    verify_request_count(test_id, "POST", "/api/v1/submit/prompt-analyzer", None, 1)
