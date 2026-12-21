"""Local Ollama LLM client."""

import anthropic


def generate_grounded_answer(prompt: str) -> str:
    """Generate an answer using the local Qwen model."""
    try:
        with anthropic.Anthropic(base_url="http://127.0.0.1:11434", api_key="ollama", timeout=180.0) as client:
            message = client.messages.create(model="qwen2.5:3b", max_tokens=512, messages=[{"role": "user", "content": prompt}])
        return message.content[0].text.strip()
    except anthropic.APIConnectionError as exc:
        raise RuntimeError("Cannot connect to Ollama. Start Ollama and try again.") from exc
    except anthropic.NotFoundError as exc:
        raise RuntimeError("Local model not found. Run: ollama pull qwen2.5:3b") from exc
