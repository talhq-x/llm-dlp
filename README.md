# llm-dlp

A data loss prevention (DLP) and prompt security scanner for LLM applications.

## Goal

Detect sensitive data leaks (API keys, credentials, PII) and prompt injection attempts before prompts are sent to an LLM.

## Usage

```bash
python src/dlp.py
```

## Roadmap

- [x] Basic API key prefix detection (OWASP LLM02)
- [ ] Multiple secret and PII patterns
- [ ] Prompt injection detection (OWASP LLM01)
- [ ] Sensitive data masking
- [ ] CLI report output