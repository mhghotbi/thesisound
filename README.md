# Thesisound

[![CI](https://github.com/mhghotbi/thesisound/actions/workflows/ci.yml/badge.svg)](https://github.com/mhghotbi/thesisound/actions/workflows/ci.yml)

**Thesisound is an evidence-grounded Persian educational podcast generator.** You give it a topic and sources; it writes a Persian script in which each content turn cites claims and evidence from those sources, then turns the script into audio. The interface and the rest of this README are in Persian.

## Pipeline

1. **Brief:** topic, audience, length and mode, confirmed by the user.
2. **Sources:** uploaded PDF, EPUB, DOCX, TXT or Markdown files, or web pages found with Gemini Search.
3. **Parsing:** a parse-quality gate, then the user confirms the corpus.
4. **Evidence:** documents are split into semantic blocks; evidence excerpts and claims are extracted.
5. **Coverage gate:** generation stops if the sources cannot support the requested length.
6. **Plan:** the user reviews and approves an episode plan.
7. **Script:** a Persian script, with deterministic checks and a separate verification step.
8. **Audio:** Gemini TTS, then ASR transcribes the audio and compares it with the script; failed segments are regenerated.
9. **Assembly:** FFmpeg normalizes and joins the segments.

## How quality is checked

- **On every push** ([CI](.github/workflows/ci.yml)): Ruff lint, the pytest suite (with no model API keys), and a dry run that validates the [golden evaluation cases](benchmarks/eval/README.md) without calling a model.
- **On demand** ([workflow](.github/workflows/golden-eval.yml)): the golden cases run through the real models, up to the script, against the thresholds in [`gates.toml`](benchmarks/eval/gates.toml). This costs API money, so it is not part of CI. The last [recorded runs](benchmarks/eval/reports/) (August 2026) did not complete any case, so there are no quality scores yet.
- **Not yet measured:** Persian script and voice quality, ASR thresholds, latency and cost on live runs.

## Status

In development. It runs locally and is not deployed as a hosted service.

## Run it

You need Python 3.12+, [`uv`](https://docs.astral.sh/uv/), FFmpeg on `PATH` and a Gemini API key.

```bash
uv sync --extra dev --extra web-ui --extra gemini
cp .env.example .env          # then set GEMINI_API_KEY
uv run thesisound doctor      # checks the setup
uv run thesisound-web         # http://127.0.0.1:8000
```

Development login: phone `09120000000`, code `999999`. Tests: `uv run pytest`.

---

«مقال» ابزاری برای تبدیل موضوع و منابع کاربر به پادکست فارسی منبع‌محور، قابل‌ردیابی و قابل‌ممیزی است. `Thesisound` نام مخزن کد است، نه نام محصول. امروز به‌صورت محلی اجرا می‌شود؛ مقصدش وب میزبانی‌شده با حساب‌های کاربری واقعی است.

## مسیر فعلی محصول

```text
OTP login
→ create project and confirm Research Brief
→ upload sources OR discover candidates with Gemini Google Search
→ capture selected URLs with Gemini URL Context
→ parse-quality gate
→ explicitly confirm corpus
→ semantic blocks
→ hierarchical document mapping for large sources
→ evidence and claims
→ coverage audit and supported-duration gate
→ review and approve Episode Plan
→ grounded Persian script
→ deterministic checks and independent verification
→ explicitly start audio generation
→ TTS-safe chunking
→ Gemini TTS
→ WAV validation
→ Gemini ASR
→ expected-vs-heard QA
→ targeted regeneration
→ FFmpeg normalization and assembly
→ verified final WAV
→ COMPLETE
```

کاربر می‌تواند فقط موضوع یا عنوان را وارد کند و در مرحله منابع، «پیدا و اضافه‌کردن خودکار» را بزند. نتیجه Search به‌تنهایی evidence نیست: URL انتخاب‌شده باید جداگانه بازیابی، به متن ساختاری تبدیل و از quality gate عبور کند.

## نصب برای اجرای کامل محلی

نیازمندی‌های پایه:

- Python 3.12 یا جدیدتر؛
- `uv`؛
- FFmpeg روی `PATH`؛
- کلید Gemini برای مدل، Search، URL Context، TTS و ASR.

نصب UI، Gemini و ابزار توسعه:

```bash
uv sync --extra dev --extra web-ui --extra gemini
cp .env.example .env
```

برای PDFهای پیچیده‌تر، Docling و MinerU را هم نصب کنید:

```bash
uv sync --extra dev --extra web-ui --extra gemini --extra parsers
```

با `--extra parsers` فرمان `mineru` داخل `.venv` قرار می‌گیرد و به‌عنوان fallback برای PDFهای scan/complex در دسترس است.

در `.env` حداقل این مقدار را تنظیم کنید:

```dotenv
GEMINI_API_KEY=...
```

## بررسی محیط پیش از هزینه API

```bash
uv run thesisound doctor
```

این فرمان موارد زیر را بررسی می‌کند:

- تنظیم بودن `GEMINI_API_KEY`؛
- نصب `google-genai`؛
- فعال بودن Google Search و URL Context؛
- وجود FFmpeg؛
- writable بودن workspace و ingestion artifact roots؛
- parserهای واقعاً در دسترس.

همین preflight داخل UI نیز پیش از عملیات provider enforce می‌شود.

## اجرای وب

```bash
uv run thesisound-web
```

سپس باز کنید:

```text
http://127.0.0.1:8000
```

ورود توسعه‌ای پیش‌فرض:

```text
phone: 09120000000
otp:   999999
```

OTP تستی فقط در development مجاز است. startup در production با OTP تستی، demo mode، cookie ناامن یا secret پیش‌فرض رد می‌شود.

## تست دستی از ابتدا تا انتها

1. وارد شوید.
2. پروژه جدید بسازید و موضوع، مخاطب، مدت و mode را مشخص کنید.
3. Research Brief را بررسی و صریحاً تأیید کنید.
4. یکی از دو مسیر منبع را انتخاب کنید:
   - PDF، EPUB، DOCX، TXT یا Markdown بارگذاری کنید؛ یا
   - فقط با موضوع پروژه، Gemini Search را اجرا کنید و منابع را دستی یا خودکار اضافه کنید.
5. وضعیت انسانی quality gate را بخوانید. جزئیات parser/verdict در بخش فنی قرار دارد.
6. منابع آماده را انتخاب و corpus را تأیید کنید.
7. منتظر ساخت semantic blocks، document map، evidence و claims بمانید. اسناد بزرگ به‌صورت سلسله‌مراتبی و بدون truncation map می‌شوند.
8. Coverage Audit و مدت قابل‌پشتیبانی را بررسی کنید.
9. Episode Plan را صریحاً تأیید کنید.
10. سناریو، verifier result و source trace را بررسی کنید.
11. از همان صفحه روی «ادامه به ساخت صوت» بزنید.
12. preflight صوت را بررسی و تولید را شروع کنید.
13. chunkها، ASR diff، regeneration و فایل نهایی را بررسی کنید.
14. WAV نهایی را پخش یا دانلود کنید.

در همه صفحات پروژه، نوار جابه‌جایی مراحل وجود دارد. بازگشت برای اصلاح Brief یا Sources خروجی‌های وابسته را به `archive/revisions/` منتقل می‌کند؛ فایل‌های خام حذف نمی‌شوند و خروجی stale دوباره مصرف نمی‌شود.

## فرمان‌های CLI اصلی

```bash
uv run thesisound doctor
uv run thesisound init "آرنت و مفهوم کنش"
uv run thesisound status <project-id>
uv run thesisound parse source.pdf --parser auto --output parse-result.json
uv run thesisound analyze-source <project-id> parse-result.json
uv run thesisound search-web "آرنت و مفهوم کنش"
uv run thesisound prepare-episode <project-id>
uv run thesisound prepare-script <project-id>
uv run thesisound prepare-audio <project-id>
uv run thesisound audio-status <project-id>
```

## قواعد اصلی pipeline

- metadata، snippet یا abstract به‌تنهایی evidence متن کامل نیست.
- URL جست‌وجوشده فقط بعد از capture و quality gate می‌تواند وارد corpus شود.
- parse، block ID و locator به مدت خروجی وابسته نیستند.
- سند بزرگ truncate یا بر اساس تعداد کاراکتر کور slice نمی‌شود؛ تقسیم روی مرز semantic block/heading انجام و سپس global map merge می‌شود.
- breadth و depth تحلیل به مدت، مخاطب و mode وابسته‌اند.
- مدل حق ساختن source ID، locator، evidence ID، claim ID، segment ID یا turn ID را ندارد.
- supporting excerpt باید واقعاً در source block موجود باشد.
- corpus ناکافی با padding به مدت هدف نمی‌رسد.
- ادامه با corpus ناکافی مجاز نیست؛ باید مدت، منبع یا تمرکز تغییر کند.
- هر turn محتوایی باید claim و evidence معتبر داشته باشد.
- writer تنها verifier خروجی خودش نیست.
- script و audio به hash نسخه بالادستی متصل‌اند.
- retry artifactهای سالم را دوباره تولید نمی‌کند.
- rewind خروجی downstream را archive و invalid می‌کند.
- final audio فقط وقتی serve می‌شود که checksum و binding آن معتبر باشد.

## artifactها

```text
workspaces/<project-id>/
  project.json
  ui-source-manifest.json
  web-search-candidates.json
  corpus-build-run.json
  episode-planning-run.json
  script-build-run.json
  audio-build-run.json

  uploads/
    <source-id>/...
    web/<source-id>/*.web.md

  sources/<source-id>/
    parsed-document.json
    document-blocks.jsonl
    document-map.json
    evidence-items.jsonl
    claim-ledger.json

  episode/
    coverage-report.json
    budget-report.json
    episode-plan.json
    evidence-packs.jsonl

  script/
    glossary.json
    script-draft.json
    checks.json
    verification.json
    script-revised.json

  audio/
    chunks.json
    segments/*.wav
    transcripts/*.json
    qa/*.json
    final.wav
    manifest.json

  archive/revisions/<timestamp>/
    revision.json
    sources/
    episode/
    script/
    audio/
    runs/
```

## وضعیت milestoneها

- M0 Scaffold and contracts: implemented
- M1 Document ingestion: implemented
- M2 Structured model execution: implemented
- M3 Evidence pipeline: implemented
- M4 Episode preparation: implemented
- M5 Verified Persian script: implemented
- M6 TTS, ASR, and Audio QA: implemented in code
- M6.5 Local Operator UI: implemented through final audio review
- M7 Gemini Source Discovery vertical slice: implemented; general crawler and authority ranking remain open
- M8 Full cross-source semantic reconciliation: retired, replaced by the learning-companion phases P0–P6
- M9 Separate end-user UI: retired; one interface serves every account
- M10 Production persistence, jobs and deployment: open; an OTP SMS adapter (Kavenegar) exists

Current phase status is in [`STATUS.md`](STATUS.md).

## چیزی که هنوز اثبات نشده است

کد مسیر کامل وجود دارد، اما کیفیت واقعی هنوز باید با اجرای زنده سنجیده شود:

- کیفیت استخراج PDF فارسی و OCR؛
- completeness واقعی URL Context در انواع سایت‌ها و paywallها؛
- کیفیت authority ranking در Source Discovery؛
- رفتار مدل‌های تنظیم‌شده در API واقعی؛
- تلفظ، prosody و تفکیک voiceهای فارسی؛
- دقت ASR و thresholdهای QA؛
- latency، هزینه و regeneration rate؛
- تجربه شنیداری blind review.

## اسناد مهم

See [`docs/README.md`](docs/README.md) for the full documentation index.

- [`STATUS.md`](STATUS.md)
- [`docs/01-foundations/02-architecture.md`](docs/01-foundations/02-architecture.md)
- [`docs/02-pipeline/04-output-aware-analysis-budget.md`](docs/02-pipeline/04-output-aware-analysis-budget.md)
- [`docs/02-pipeline/05-episode-preparation.md`](docs/02-pipeline/05-episode-preparation.md)
- [`docs/02-pipeline/06-persian-script-pipeline.md`](docs/02-pipeline/06-persian-script-pipeline.md)
- [`docs/03-web-ui/02-interface-state-model.md`](docs/03-web-ui/02-interface-state-model.md)
- [`docs/03-web-ui/04-error-and-recovery-ux.md`](docs/03-web-ui/04-error-and-recovery-ux.md)
- [`docs/03-web-ui/09-audio-vertical-slice.md`](docs/03-web-ui/09-audio-vertical-slice.md)
- [`docs/03-web-ui/10-local-live-e2e-runbook.md`](docs/03-web-ui/10-local-live-e2e-runbook.md)
- [`docs/04-integrations/02-source-discovery-large-docs-and-revision.md`](docs/04-integrations/02-source-discovery-large-docs-and-revision.md)
- [`docs/05-ui-redesign/02-ui-redesign-spec.md`](docs/05-ui-redesign/02-ui-redesign-spec.md) — current UI target
- [`docs/06-operations/01-server-mono-process-adoption.md`](docs/06-operations/01-server-mono-process-adoption.md)
- [`docs/06-operations/03-production-sop.md`](docs/06-operations/03-production-sop.md) — production gates and human-only decisions
- [`benchmarks/eval/README.md`](benchmarks/eval/README.md) — frozen machine-checkable golden evaluation

## Model routing and Okian provider

Structured-text stages are routed through `config/model-routing.toml`. The committed
configuration keeps every stage on Gemini. Okian is available as an OpenAI-compatible
provider through `OKIAN_BASE_URL` and `OKIAN_API_KEY`, but credentials alone do not
activate it. Define an Okian profile and assign a stage explicitly, or use
`THESISOUND_MODEL_ROUTE_OVERRIDES` for a deployment-specific override.

See `docs/04-integrations/06-okian-provider-and-model-routing.md`.

