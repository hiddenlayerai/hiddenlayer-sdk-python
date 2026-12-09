import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    CanonicalInteraction,
    CanonicalInteractionMessage,
    ContentPart_DecisionAnswer,
    ContentPart_DecisionQuestion,
    ContentPart_Text,
    ContentPart_ToolResult,
    ContentPart_ToolUse,
    ForbiddenError,
    InteractionEvaluationRequestMetadata,
    InternalServerError,
    ServiceUnavailableError,
    ToolBase,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_runtime_evaluate_interaction() -> None:
    """Test evaluate_interaction endpoint with WireMock"""
    test_id = "runtime.evaluate_interaction.0"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4-turbo",
            requester_id="user-12345",
            provider="openai",
            external_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_with_tools_canonical() -> None:
    """Test evaluate_interaction endpoint (Interaction Evaluation Request with Tools (canonical) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.1"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="claude-3-opus-20240229",
            requester_id="agent-service-001",
            provider="anthropic",
            external_session_id="sess_7c2f1a3b9d4e5f6a",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        ),
                        ContentPart_ToolUse(
                            id="call_abc123",
                            tool_name="web_search",
                        ),
                    ],
                ),
                CanonicalInteractionMessage(
                    role="tool",
                    content=[
                        ContentPart_ToolResult(
                            id="call_abc123",
                            result="The weather in San Francisco is sunny, 72°F.",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
            tools_available=[
                ToolBase(
                    name="get_weather",
                    description="Get current weather for a location",
                    parameters={
                        "type": "object",
                        "properties": {"location": {"type": "string"}},
                        "required": ["location"],
                    },
                )
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_open_ai_chat_completions() -> None:
    """Test evaluate_interaction endpoint (Interaction Evaluation Request (OpenAI Chat Completions) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.2"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4-turbo",
            requester_id="agent-service-001",
            provider="openai",
            external_session_id="sess_chat_completions_agent_01",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="system",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="tool",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_open_ai_responses() -> None:
    """Test evaluate_interaction endpoint (Interaction Evaluation Request (OpenAI Responses) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.3"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4o",
            requester_id="agent-service-002",
            provider="openai",
            external_session_id="sess_responses_api_agent_01",
        ),
        interaction={
            "model": "gpt-4o",
            "instructions": "You are a helpful research assistant with access to tools.",
            "input": [
                {
                    "type": "message",
                    "role": "user",
                    "content": "What's the weather in San Francisco, and should I bring an umbrella?",
                },
                {
                    "type": "function_call",
                    "call_id": "call_weather_001",
                    "name": "get_weather",
                    "arguments": '{"location":"San Francisco"}',
                },
                {
                    "type": "function_call_output",
                    "call_id": "call_weather_001",
                    "output": '{"temperature": 62, "conditions": "rain", "humidity": 88}',
                },
                {
                    "type": "message",
                    "role": "assistant",
                    "content": [
                        {
                            "type": "output_text",
                            "text": "It's currently 62°F and raining in San Francisco. Yes, you should bring an umbrella.",
                        }
                    ],
                },
            ],
            "tools": [
                {
                    "type": "function",
                    "name": "get_weather",
                    "description": "Get current weather for a location.",
                    "parameters": {
                        "type": "object",
                        "properties": {"location": {"type": "string", "description": "City name or coordinates."}},
                        "required": ["location"],
                    },
                }
            ],
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_anthropic_messages() -> None:
    """Test evaluate_interaction endpoint (Interaction Evaluation Request (Anthropic Messages) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.4"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="claude-3-5-sonnet-20240620",
            requester_id="agent-service-003",
            provider="anthropic",
            external_session_id="sess_anthropic_agent_01",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        ),
                        ContentPart_ToolUse(
                            id="call_abc123",
                            tool_name="web_search",
                        ),
                    ],
                ),
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_ToolResult(
                            id="call_abc123",
                            result="The weather in San Francisco is sunny, 72°F.",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_type_safe_system_one() -> None:
    """Test evaluate_interaction endpoint (Interaction Evaluation Request (TypeSafe System One) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.5"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="jev-latest",
            requester_id="support-triage",
            provider="typesafe",
            external_session_id="sess_typesafe_triage_01",
        ),
        interaction={
            "model": "jev-latest",
            "state": "Help! My payouts have been failing for 3 days.",
            "questions": {
                "is_urgent": {"type": "noul", "instructions": "Does this convey urgency?"},
                "department": {
                    "type": "choice",
                    "instructions": "Which team should handle this ticket?",
                    "criteria": {"billing": "Payments and refunds", "technical": "Bugs and outages"},
                },
            },
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_open_ai_decisions() -> None:
    """Test evaluate_interaction endpoint (Interaction Evaluation Request (OpenAI Decisions) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.6"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-6-luna",
            requester_id="user-8f3a",
            provider="openai",
            external_session_id="sess_openai_decisions_01",
        ),
        interaction={
            "model": "gpt-6-luna",
            "input": "My order arrived with a cracked screen.",
            "questions": [
                {"type": "predicate", "name": "visible_damage", "instructions": "Is there visible damage?"},
                {
                    "type": "choice",
                    "name": "department",
                    "instructions": "Which department should handle this?",
                    "choices": [{"value": "billing"}, {"value": "support"}],
                },
            ],
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_with_decisions_canonical_type_safe_system_one() -> (
    None
):
    """Test evaluate_interaction endpoint (Interaction Evaluation Request with Decisions (canonical, TypeSafe System One) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.7"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="jev-1.13.0",
            requester_id="support-triage",
            provider="typesafe",
            external_session_id="sess_typesafe_triage_01",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        ),
                        ContentPart_DecisionQuestion(
                            decision_question_payload={
                                "type": "choice",
                                "instructions": "Which team should handle this ticket?",
                                "criteria": {"billing": "Payments and refunds", "technical": "Bugs and outages"},
                            },
                        ),
                        ContentPart_DecisionQuestion(
                            decision_question_payload={
                                "type": "choice",
                                "instructions": "Which team should handle this ticket?",
                                "criteria": {"billing": "Payments and refunds", "technical": "Bugs and outages"},
                            },
                        ),
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_DecisionAnswer(
                            decision_answer_payload={"type": "choice", "choice": "billing", "confidence": 0.81},
                        ),
                        ContentPart_DecisionAnswer(
                            decision_answer_payload={"type": "choice", "choice": "billing", "confidence": 0.81},
                        ),
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_interaction_evaluation_request_with_decisions_canonical_open_ai_decisions() -> (
    None
):
    """Test evaluate_interaction endpoint (Interaction Evaluation Request with Decisions (canonical, OpenAI Decisions) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.8"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-6-luna",
            requester_id="user-8f3a",
            provider="openai",
            external_session_id="sess_openai_decisions_01",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        ),
                        ContentPart_DecisionQuestion(
                            decision_question_payload={
                                "type": "choice",
                                "instructions": "Which team should handle this ticket?",
                                "criteria": {"billing": "Payments and refunds", "technical": "Bugs and outages"},
                            },
                        ),
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_DecisionAnswer(
                            decision_answer_payload={"type": "choice", "choice": "billing", "confidence": 0.81},
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_evaluation_response_with_no_detections() -> None:
    """Test evaluate_interaction endpoint (Evaluation Response with No Detections example) with WireMock"""
    test_id = "runtime.evaluate_interaction.9"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4-turbo",
            requester_id="user-12345",
            provider="openai",
            external_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_evaluation_response_with_redaction() -> None:
    """Test evaluate_interaction endpoint (Evaluation Response with Redaction example) with WireMock"""
    test_id = "runtime.evaluate_interaction.10"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4-turbo",
            requester_id="user-12345",
            provider="openai",
            external_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_evaluation_response_with_block() -> None:
    """Test evaluate_interaction endpoint (Evaluation Response with Block example) with WireMock"""
    test_id = "runtime.evaluate_interaction.11"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4-turbo",
            requester_id="user-12345",
            provider="openai",
            external_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_evaluation_response_open_ai_chat_completions() -> None:
    """Test evaluate_interaction endpoint (Evaluation Response (OpenAI Chat Completions) example) with WireMock"""
    test_id = "runtime.evaluate_interaction.12"
    client = get_client(test_id)
    client.runtime.evaluate_interaction(
        hl_project_id="internal-search-chatbot",
        metadata=InteractionEvaluationRequestMetadata(
            model="gpt-4-turbo",
            requester_id="user-12345",
            provider="openai",
            external_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        ),
        interaction=CanonicalInteraction(
            messages=[
                CanonicalInteractionMessage(
                    role="user",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
                CanonicalInteractionMessage(
                    role="assistant",
                    content=[
                        ContentPart_Text(
                            text="Hello, how can I help you today?",
                        )
                    ],
                ),
            ],
        ),
    )
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_throws_bad_request_error() -> None:
    """Test evaluate_interaction endpoint error response (BadRequestError) with WireMock"""
    test_id = "runtime.evaluate_interaction.13"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.runtime.evaluate_interaction(
            metadata=InteractionEvaluationRequestMetadata(
                model="model",
                requester_id="requester_id",
                provider="provider",
            ),
            interaction=CanonicalInteraction(
                messages=[
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                ],
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_throws_unauthorized_error() -> None:
    """Test evaluate_interaction endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "runtime.evaluate_interaction.14"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.runtime.evaluate_interaction(
            metadata=InteractionEvaluationRequestMetadata(
                model="model",
                requester_id="requester_id",
                provider="provider",
            ),
            interaction=CanonicalInteraction(
                messages=[
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                ],
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_throws_forbidden_error() -> None:
    """Test evaluate_interaction endpoint error response (ForbiddenError) with WireMock"""
    test_id = "runtime.evaluate_interaction.15"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.runtime.evaluate_interaction(
            metadata=InteractionEvaluationRequestMetadata(
                model="model",
                requester_id="requester_id",
                provider="provider",
            ),
            interaction=CanonicalInteraction(
                messages=[
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                ],
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_throws_unprocessable_entity_error() -> None:
    """Test evaluate_interaction endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "runtime.evaluate_interaction.16"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.runtime.evaluate_interaction(
            metadata=InteractionEvaluationRequestMetadata(
                model="model",
                requester_id="requester_id",
                provider="provider",
            ),
            interaction=CanonicalInteraction(
                messages=[
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                ],
            ),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_throws_internal_server_error() -> None:
    """Test evaluate_interaction endpoint error response (InternalServerError) with WireMock"""
    test_id = "runtime.evaluate_interaction.17"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.runtime.evaluate_interaction(
            metadata=InteractionEvaluationRequestMetadata(
                model="model",
                requester_id="requester_id",
                provider="provider",
            ),
            interaction=CanonicalInteraction(
                messages=[
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                ],
            ),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_interaction_throws_service_unavailable_error() -> None:
    """Test evaluate_interaction endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "runtime.evaluate_interaction.18"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.runtime.evaluate_interaction(
            metadata=InteractionEvaluationRequestMetadata(
                model="model",
                requester_id="requester_id",
                provider="provider",
            ),
            interaction=CanonicalInteraction(
                messages=[
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                    CanonicalInteractionMessage(
                        role="role",
                        content=[
                            ContentPart_Text(
                                text="text",
                            ),
                            ContentPart_Text(
                                text="text",
                            ),
                        ],
                    ),
                ],
            ),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/detection/v2/interaction-evaluations", None, 1)


def test_runtime_evaluate_request() -> None:
    """Test evaluate_request endpoint with WireMock"""
    test_id = "runtime.evaluate_request.0"
    client = get_client(test_id)
    client.runtime.evaluate_request(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "gpt-4",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "What is the capital of France?"},
            ],
            "max_tokens": 1000,
            "temperature": 0.7,
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/request-evaluations", None, 1)


def test_runtime_evaluate_request_open_ai_responses_api_request() -> None:
    """Test evaluate_request endpoint (OpenAI Responses API Request example) with WireMock"""
    test_id = "runtime.evaluate_request.1"
    client = get_client(test_id)
    client.runtime.evaluate_request(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "gpt-4o",
            "input": [{"type": "message", "role": "user", "content": "What is the capital of France?"}],
            "instructions": "You are a helpful assistant.",
            "max_output_tokens": 1000,
            "temperature": 0.7,
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/request-evaluations", None, 1)


def test_runtime_evaluate_request_anthropic_messages_request() -> None:
    """Test evaluate_request endpoint (Anthropic Messages Request example) with WireMock"""
    test_id = "runtime.evaluate_request.2"
    client = get_client(test_id)
    client.runtime.evaluate_request(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "claude-3-sonnet-20240229",
            "max_tokens": 1024,
            "system": "You are a helpful assistant.",
            "messages": [{"role": "user", "content": "What is the capital of France?"}],
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/request-evaluations", None, 1)


def test_runtime_evaluate_request_type_safe_system_one_request() -> None:
    """Test evaluate_request endpoint (TypeSafe System One Request example) with WireMock"""
    test_id = "runtime.evaluate_request.3"
    client = get_client(test_id)
    client.runtime.evaluate_request(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "jev-latest",
            "state": "Help! My payouts have been failing for 3 days.",
            "questions": {
                "is_urgent": {"type": "noul", "instructions": "Does this convey urgency?"},
                "department": {
                    "type": "choice",
                    "instructions": "Which team should handle this ticket?",
                    "criteria": {"billing": "Payments and refunds", "technical": "Bugs and outages"},
                },
            },
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/request-evaluations", None, 1)


def test_runtime_evaluate_request_open_ai_decisions_request() -> None:
    """Test evaluate_request endpoint (OpenAI Decisions Request example) with WireMock"""
    test_id = "runtime.evaluate_request.4"
    client = get_client(test_id)
    client.runtime.evaluate_request(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "gpt-6-luna",
            "input": "My order arrived with a cracked screen.",
            "safety_identifier": "user-8f3a",
            "questions": [
                {"type": "predicate", "name": "visible_damage", "instructions": "Is there visible damage?"},
                {
                    "type": "choice",
                    "name": "department",
                    "instructions": "Which department should handle this?",
                    "choices": [{"value": "billing"}, {"value": "support"}],
                },
            ],
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/request-evaluations", None, 1)


def test_runtime_evaluate_request_blocked_type_safe_system_one_or_open_ai_decisions_payload() -> None:
    """Test evaluate_request endpoint (Blocked TypeSafe System One or OpenAI Decisions payload example) with WireMock"""
    test_id = "runtime.evaluate_request.5"
    client = get_client(test_id)
    client.runtime.evaluate_request(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "gpt-4",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "What is the capital of France?"},
            ],
            "max_tokens": 1000,
            "temperature": 0.7,
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/request-evaluations", None, 1)


def test_runtime_evaluate_response() -> None:
    """Test evaluate_response endpoint with WireMock"""
    test_id = "runtime.evaluate_response.0"
    client = get_client(test_id)
    client.runtime.evaluate_response(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "id": "chatcmpl-abc123",
            "object": "chat.completion",
            "created": 1704067200,
            "model": "gpt-4",
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": "The capital of France is Paris."},
                    "finish_reason": "stop",
                }
            ],
            "usage": {"prompt_tokens": 25, "completion_tokens": 10, "total_tokens": 35},
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/response-evaluations", None, 1)


def test_runtime_evaluate_response_open_ai_responses_api_response() -> None:
    """Test evaluate_response endpoint (OpenAI Responses API Response example) with WireMock"""
    test_id = "runtime.evaluate_response.1"
    client = get_client(test_id)
    client.runtime.evaluate_response(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "id": "resp_abc123",
            "object": "response",
            "created_at": 1704067200,
            "model": "gpt-4o",
            "output": [
                {
                    "type": "message",
                    "id": "msg_abc123",
                    "role": "assistant",
                    "content": [{"type": "output_text", "text": "The capital of France is Paris."}],
                }
            ],
            "usage": {"input_tokens": 25, "output_tokens": 10, "total_tokens": 35},
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/response-evaluations", None, 1)


def test_runtime_evaluate_response_anthropic_messages_response() -> None:
    """Test evaluate_response endpoint (Anthropic Messages Response example) with WireMock"""
    test_id = "runtime.evaluate_response.2"
    client = get_client(test_id)
    client.runtime.evaluate_response(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "id": "msg_abc123",
            "type": "message",
            "role": "assistant",
            "content": [{"type": "text", "text": "The capital of France is Paris."}],
            "model": "claude-3-sonnet-20240229",
            "stop_reason": "end_turn",
            "usage": {"input_tokens": 25, "output_tokens": 10},
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/response-evaluations", None, 1)


def test_runtime_evaluate_response_type_safe_system_one_response() -> None:
    """Test evaluate_response endpoint (TypeSafe System One Response example) with WireMock"""
    test_id = "runtime.evaluate_response.3"
    client = get_client(test_id)
    client.runtime.evaluate_response(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "jev-1.13.0",
            "answers": {
                "is_urgent": {"type": "noul", "noul": 0.95},
                "department": {
                    "type": "choice",
                    "choice": "billing",
                    "probabilities": {"billing": 0.88, "technical": 0.12},
                    "confidence": 0.81,
                },
            },
            "usage": {"input_tokens": 318, "output_tokens": 34},
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/response-evaluations", None, 1)


def test_runtime_evaluate_response_open_ai_decisions_response() -> None:
    """Test evaluate_response endpoint (OpenAI Decisions Response example) with WireMock"""
    test_id = "runtime.evaluate_response.4"
    client = get_client(test_id)
    client.runtime.evaluate_response(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "model": "gpt-6-luna",
            "answers": [{"type": "predicate", "name": "visible_damage", "probability": 0.92}, {"type": "refusal"}],
            "usage": {"input_tokens": 212, "output_tokens": 3, "total_tokens": 215},
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/response-evaluations", None, 1)


def test_runtime_evaluate_response_blocked_type_safe_system_one_or_open_ai_decisions_payload() -> None:
    """Test evaluate_response endpoint (Blocked TypeSafe System One or OpenAI Decisions payload example) with WireMock"""
    test_id = "runtime.evaluate_response.5"
    client = get_client(test_id)
    client.runtime.evaluate_response(
        hl_project_id="internal-search-chatbot",
        hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
        request={
            "id": "chatcmpl-abc123",
            "object": "chat.completion",
            "created": 1704067200,
            "model": "gpt-4",
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": "The capital of France is Paris."},
                    "finish_reason": "stop",
                }
            ],
            "usage": {"prompt_tokens": 25, "completion_tokens": 10, "total_tokens": 35},
        },
    )
    verify_request_count(test_id, "POST", "/detection/v2/response-evaluations", None, 1)
