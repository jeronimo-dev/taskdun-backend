import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

def gerar_resposta_claude(
    user_message: str,
    system_prompt: str = None,
    model: str = None,
    max_tokens: int = 2000,
    temperature: float = 1.0
) -> str:
    """
    Envia mensagem para Claude 4.1 e retorna a resposta.
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY não está definido no .env")

    if model is None:
        model = os.getenv("CLAUDE_MODEL", "claude-opus-4-1-20250805")

    client = Anthropic(api_key=api_key)
    messages = [
        {"role": "user", "content": user_message}
    ]
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        temperature=temperature,
        system=system_prompt,
        messages=messages
    )
    return response.content[0].text if hasattr(response, 'content') and response.content and len(response.content) > 0 else str(response)