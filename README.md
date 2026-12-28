# AI news briefing

**Dinesan Salimkumar** · [GitHub](https://github.com/Idineshs) · [LinkedIn](https://www.linkedin.com/in/idineshs/)

Four fictional feed entries arrive. One repeats a link, another has expired. The local preview shows exactly two stories. Previewing leaves delivery history untouched.

```mermaid
flowchart LR
  R[RSS or Atom] --> T[30 hour UTC window] --> U[Unique links]
  U --> S[Newest eight] --> M[Optional Gemini summaries]
  M --> P[Preview]
  M --> E[Explicit SMTP send] --> H[Update local history]
```

## Try the offline preview

After setup, run `python digest_agent.py`. The [sample feed](sample.xml) uses a fixed clock. Its example.org links are illustrative.

```text
1. DuckDB lab publishes a claims reconciliation exercise
   https://example.org/dbt
2. Voice intake team adds a human review queue
   https://example.org/voice
```

## Optional network modes

- `python digest_agent.py --live` requests headlines from the configured O’Reilly, Verge and TechCrunch feeds. Missing dates, future dates and entries older than 30 hours are skipped. Deduplication removes URL fragments but preserves query parameters.
- Copy `.env.example` to `.env` locally. Adding `--summarize` to live mode sends selected headlines and snippets to the configured Gemini model. Review summaries against the sources. Model errors fall back to headlines.
- Adding `--send` to live mode sends that run's results through Gmail SMTP. Configure SENDER_EMAIL, APP_PASSWORD and comma-separated RECIPIENT_EMAIL first. Use consenting recipients. Each command fetches again, so a previous preview may differ.

[Delivery tests](test_digest.py) use a mock sender. The latest 2,000 successfully submitted links are retained in seen_urls.json. Run one process at a time. Partial SMTP acceptance or a crash before history is saved can cause repeats. Check delivery before retrying. Feed availability and publisher reuse terms can change.

## Setup on macOS or Linux

Use Python 3.12 in this directory. These checks run without external service credentials.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
```

## Authorship

© 2026 Dinesan Salimkumar. All rights reserved for original contributions. Please credit the author and do not present this project as your own. ChatGPT assisted with this portfolio revision, implementation and testing. Third-party materials retain their own terms.
