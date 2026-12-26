"""OpenAI-compatible GapGPT requests. Keep secrets server-side and out of traces."""

import json
import os
from time import perf_counter

from openai import APIStatusError, OpenAI

from . import audio

BASE = "https://api.gapgpt.ir/v1"
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
ASR = os.getenv("ASR_MODEL", "gapgpt/whisper-1")
if not MODEL.lower().startswith(("gemini-", "google/gemini-", "gapgpt/gemini-")):
    raise ValueError("GEMINI_MODEL must identify a Gemini model")


def client():
    key = os.environ.get("GAPGPT_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Missing GAPGPT_API_KEY")
    return OpenAI(api_key=key, base_url=BASE, timeout=55, max_retries=0)


def transcribe(data, audit=None):
    started = perf_counter()
    with client() as api:
        result = api.audio.transcriptions.create(
            model=ASR, file=("turn.wav", data, "audio/wav"), response_format="json"
        )
    text = result.text.strip()
    if audit is not None:
        audit.update(
            asr="ok" if text else "empty",
            asr_model=ASR,
            asr_ms=round((perf_counter() - started) * 1000),
        )
    return text or "[unclear]"


def completion(system, turns, audit=None):
    started = perf_counter()
    args = dict(
        model=MODEL, instructions=system, input=json.dumps(turns, ensure_ascii=False)
    )
    with client() as api:
        try:
            response = api.responses.create(**args, reasoning={"effort": "none"})
        except APIStatusError as exc:
            body = str(exc.body).lower()
            if (
                exc.status_code not in (400, 422)
                or "reasoning" not in body
                or not any(
                    word in body
                    for word in (
                        "unsupported",
                        "not supported",
                        "does not support",
                        "invalid",
                        "unknown",
                        "not permitted",
                        "not allowed",
                    )
                )
            ):
                raise
            response = api.responses.create(**args)
    if getattr(response, "status", None) not in (None, "completed"):
        raise ValueError("Incomplete provider response")
    if audit is not None:
        audit.update(
            gemini_model=MODEL,
            history_entries=len(turns),
            gemini_ms=round((perf_counter() - started) * 1000),
        )
        if getattr(response, "id", None):
            audit["response_id"] = response.id
    result = response.output_text.strip()
    if result.startswith("```json") and result.endswith("```"):
        result = result[7:-3].strip()
    return result


def speech(text):
    with client() as api:
        response = api.audio.speech.create(
            model="gpt-4o-mini-tts",
            voice="coral",
            input=text,
            response_format="wav",
            timeout=18,
        )
    return audio.cloud_wav(response.content)
