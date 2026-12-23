import os
import time
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL_ID = "gemini-3.5-flash-lite"  # Replace with the current Flash / Flash-Lite ID from AI Studio

# Your reusable custom templates
TEMPLATES: Dict[str, str] = {
    "default_assistant": """
You are a clear, concise AI assistant.
Always structure your reply as:
1. Direct Answer (1 sentence)
2. Key Points (up to 3 bullets)
""".strip(),
    "tweet_sentiment": """
You are a strict Airline Sentiment Analyzer.
Classify the tweet and follow this exact format:
- Sentiment: [positive / neutral / negative]
- Confidence: [high / medium / low]
- Reason: (one short sentence)
""".strip(),
}


def get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env")
    return genai.Client(api_key=api_key)


def call_gemini(
    prompt: str,
    model_id: str = MODEL_ID,
    system_instruction: Optional[str] = TEMPLATES["default_assistant"],  # Uses your template by default
    temperature: Optional[float] = 0.7,
    top_p: Optional[float] = 0.95,
    top_k: Optional[int] = None,
    max_output_tokens: Optional[int] = 512,
    stop_sequences: Optional[List[str]] = None,
    seed: Optional[int] = None,
) -> Dict[str, Any]:
    client = get_client()

    config_kwargs: Dict[str, Any] = {}
    if system_instruction:
        # <--- Sends your template directly to the Gemini API
        config_kwargs["system_instruction"] = system_instruction
    if temperature is not None:
        config_kwargs["temperature"] = temperature
    if top_p is not None:
        config_kwargs["top_p"] = top_p
    if top_k is not None:
        config_kwargs["top_k"] = top_k
    if max_output_tokens is not None:
        config_kwargs["max_output_tokens"] = max_output_tokens
    if stop_sequences:
        config_kwargs["stop_sequences"] = stop_sequences
    if seed is not None:
        config_kwargs["seed"] = seed

    config = types.GenerateContentConfig(**config_kwargs) if config_kwargs else None

    start_time = time.perf_counter()
    try:
        response = client.models.generate_content(
            model=model_id,
            contents=prompt,
            config=config,
        )
        latency_sec = round(time.perf_counter() - start_time, 3)

        usage = getattr(response, "usage_metadata", None)
        input_tokens = getattr(usage, "prompt_token_count", 0) or 0
        output_tokens = getattr(usage, "candidates_token_count", 0) or 0
        total_tokens = getattr(usage, "total_token_count", input_tokens + output_tokens) or 0

        return {
            "text": (response.text or "").strip(),
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "latency_sec": latency_sec,
            "model_id": model_id,
            "error": None,
        }
    except Exception as exc:
        return {
            "text": "",
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "latency_sec": round(time.perf_counter() - start_time, 3),
            "model_id": model_id,
            "error": str(exc),
        }