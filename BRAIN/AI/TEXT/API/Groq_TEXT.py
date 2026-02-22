import os
from typing import Any, Dict, List, Union

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def _map_model(model: str) -> str:
    lowered = model.lower()
    if "mixtral-8x7b" in lowered:
        return "mixtral-8x7b-32768"
    if "phi-3" in lowered:
        return "llama-3.3-70b-versatile"
    return model


def generate(
    prompt: Union[str, List[Dict[str, str]]],
    model: str = "llama-3.3-70b-versatile",
    system_prompt: str = "Keep your response short and concise.",
    temperature: float = 0.7,
    max_new_tokens: int = 512,
    top_p: float = 0.95,
    repetition_penalty: float = 1.0,
    verbose: bool = False,
    chat_template: str = "none",
) -> str:
    del repetition_penalty
    del chat_template

    api_key = os.environ.get("GROQ_AI")
    if not api_key:
        raise ValueError("GROQ_AI is missing in .env.")

    # Allow overriding the model from .env without code changes.
    resolved_model = _map_model(os.getenv("GROQ_MODEL") or model)
    client = Groq(api_key=api_key)

    # Accept either a single prompt string or a pre-built chat history.
    messages: List[Dict[str, Any]]
    if isinstance(prompt, list):
        messages = [{"role": "system", "content": system_prompt}] + prompt
    else:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ]

    if verbose:
        stream = client.chat.completions.create(
            model=resolved_model,
            messages=messages,
            temperature=temperature,
            top_p=top_p,
            max_tokens=max_new_tokens,
            stream=True,
        )
        chunks = []
        for chunk in stream:
            token = chunk.choices[0].delta.content or ""
            if token:
                print(token, end="", flush=True)
                chunks.append(token)
        return "".join(chunks).strip()

    response = client.chat.completions.create(
        model=resolved_model,
        messages=messages,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_new_tokens,
    )
    return (response.choices[0].message.content or "").strip()
