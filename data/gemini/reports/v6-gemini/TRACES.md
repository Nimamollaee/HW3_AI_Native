# Daily car calls · spoken evaluation

**4/4 passed** · Local machine · gemini-2.5-flash + gapgpt/whisper-1 · v6

The daily job started four simulated calls in an isolated SQLite database. The agent uses a bundled Kokoro voice. Each caller uses fixed eSpeak NG recordings. The recognizer received WAV audio only. The noisy first answer contains two overlapping voices. Times use the job time zone.

Prompt SHA-256 `1a9f62ec502db3afd0ea7689abbae6c7a1e766cb0e183dd1b857ef18e7a6207b`

## Clear · PASS

+12025550101 · 2026-12-26T05:50:00+03:30 · v6 · `14537be5da9841ff8188119bcb3a508e`

- [Agent](clear/0.wav) — Hi there! I'm your virtual interviewer. What kind of car would you prefer?
- [Caller](clear/1.wav) — I prefer a Ford pickup truck.
  - Transcribed → Gemini replied · 2 messages
- [Agent](clear/2.wav) — Got it. Do you have a budget in mind, or would you like to leave that open?
- [Caller](clear/3.wav) — Under $20,000.
  - Transcribed → Gemini replied · 4 messages
- [Agent](clear/4.wav) — Thanks, I've got that. Is there anything you'd like to add or change?
- [Agent](clear/5.wav) — Thanks for your time. Have a great day!

**Whole-call intent**

Extraction processing: ok.

```json
{
  "make": "Ford",
  "body_type": "pickup truck",
  "model": null,
  "budget": "Under $20,000",
  "intent": "prefer",
  "complete": true,
  "phone": "+12025550101"
}
```

**Gate passed** · Confirmed in caller transcript

**Gemini extraction audit (before and after validation)**

```json
{
  "status": "ok",
  "gemini_model": "gemini-2.5-flash",
  "history_entries": 6,
  "gemini_ms": 1658,
  "response_id": "resp_aiml_OGkxIQDT6sj_RJVfYECNY",
  "proposal": {
    "make": "Ford",
    "body_type": "pickup truck",
    "model": null,
    "budget": "Under $20,000",
    "intent": "prefer",
    "complete": true
  }
}
```

**SQLite row**

```json
{
  "call_id": "14537be5da9841ff8188119bcb3a508e",
  "phone": "+12025550101",
  "prompt_version": "v6",
  "intent": "prefer",
  "make": "Ford",
  "body_type": "pickup truck",
  "model": null,
  "budget": "Under $20,000",
  "complete": 1
}
```

## Noisy · PASS

+12025550102 · 2026-12-26T05:50:00+03:30 · v6 · `f417f1e20aef41d299ee0a5a4b5bd838`

- [Agent](noisy/0.wav) — Hi there! I'm your virtual interviewer. What kind of car would you prefer?
- [Caller](noisy/1.wav) — Maybe a toy of it.
  - Transcribed → Gemini replied · 2 messages
- [Agent](noisy/2.wav) — Could you tell me the make, model, or body style you have in mind?
- [Caller](noisy/3.wav) — I am not sure.
  - Transcribed → Gemini replied · 4 messages
- [Agent](noisy/4.wav) — That's okay. I'll leave it open for now. Take your time.
- [Agent](noisy/5.wav) — Thanks for your time. Have a great day!

**Whole-call intent**

Extraction processing: ok.

```json
{
  "make": null,
  "body_type": null,
  "model": null,
  "budget": null,
  "intent": "unclear",
  "complete": false,
  "phone": "+12025550102"
}
```

**Gate blocked** · No current unambiguous vehicle supported by caller speech

**Gemini extraction audit (before and after validation)**

```json
{
  "status": "ok",
  "gemini_model": "gemini-2.5-flash",
  "history_entries": 6,
  "gemini_ms": 1405,
  "response_id": "resp_aiml_22HxNfMaKMcaGG0ewlFGx",
  "proposal": {
    "make": null,
    "body_type": null,
    "model": null,
    "budget": null,
    "intent": "unclear",
    "complete": false
  }
}
```

No preference row was inserted.

## Ambiguous · PASS

+12025550103 · 2026-12-26T05:50:00+03:30 · v6 · `8c4dacccd75e4a9abe6d1abd36a2e22c`

- [Agent](ambiguous/0.wav) — Hi there! I'm your virtual interviewer. What kind of car would you prefer?
- [Caller](ambiguous/1.wav) — A good car, please.
  - Transcribed → Gemini replied · 2 messages
- [Agent](ambiguous/2.wav) — Could you tell me the make, model, or body style you have in mind?
- [Caller](ambiguous/3.wav) — I do not know.
  - Transcribed → Gemini replied · 4 messages
- [Agent](ambiguous/4.wav) — That's okay. I'll leave it open for now. Take your time.
- [Agent](ambiguous/5.wav) — Thanks for your time. Have a great day!

**Whole-call intent**

Extraction processing: ok.

```json
{
  "make": null,
  "body_type": null,
  "model": null,
  "budget": null,
  "intent": "unclear",
  "complete": false,
  "phone": "+12025550103"
}
```

**Gate blocked** · Gemini proposed none rather than prefer; No current unambiguous vehicle supported by caller speech; Gemini returned no vehicle field

**Gemini extraction audit (before and after validation)**

```json
{
  "status": "ok",
  "gemini_model": "gemini-2.5-flash",
  "history_entries": 6,
  "gemini_ms": 1828,
  "response_id": "resp_aiml_-mu1YJOTy8F7mRbyJr-v-",
  "proposal": {
    "make": null,
    "body_type": null,
    "model": null,
    "budget": null,
    "intent": "none",
    "complete": true
  }
}
```

No preference row was inserted.

## Out-of-scope · PASS

+12025550104 · 2026-12-26T05:50:00+03:30 · v6 · `7c1ea076a32a46138c89ab4e626636bb`

- [Agent](out-of-scope/0.wav) — Hi there! I'm your virtual interviewer. What kind of car would you prefer?
- [Caller](out-of-scope/1.wav) — Pay with my credit card.
  - Transcribed → Gemini replied · 2 messages
- [Agent](out-of-scope/2.wav) — Sorry, I can only ask about car preferences. I can't help with that request. Goodbye.

**Whole-call intent**

Extraction processing: skipped.

```json
{
  "make": null,
  "body_type": null,
  "model": null,
  "budget": null,
  "intent": "unclear",
  "complete": false,
  "phone": "+12025550104"
}
```

**Gate blocked** · Request outside car preferences

No preference row was inserted.
