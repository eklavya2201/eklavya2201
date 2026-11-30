<img src="assets/header.svg" alt="eklavya pandey - I build tools that make things run" width="100%"/>

I like building the thing between "that looks
interesting" and "it's running on my machine". Most of what's below started as
something I was annoyed by.

**AI engineer.** I build production LLM systems: agents, fine-tuned open models,
RAG, voice, evals and the infrastructure that runs them. B.Tech Computer
Engineering at Thakur College (TCET), Mumbai, graduating 2028.

## Work (the code is private, so here's what it does)

### Aatreus · Founding Member, AI Engineer · Feb 2026 – Sep 2026
**[ANTIHORIZN](https://antihorizn.com)** (formerly Synqit): prompt to product for
hardware. One prompt returns the 3D model, schematic, placed and routed PCB,
Gerbers, BOM, build guide, firmware and the parts to buy. [Live studio](https://app.antihorizn.com).

- **Agent:** plan → build → check loop with per-step tool policies and resumable
  SSE streaming. The model judges and code enforces: 85 schematic, 12 layout and 8
  mechanical rules feed an error-only self-correction loop.
- **Faraday, our own CAD model:** QLoRA fine-tune of Qwen2.5-Coder-14B on 16.5k
  verifier-filtered rows. Scored **42/48 vs GPT-5.1's 35/48** on a 7-model
  CadQuery benchmark at about half the cost per part. Served on vLLM (AWQ + LoRA)
  on a GCP L4 behind an OpenAI-compatible gateway.
- **Planner model:** Qwen3-VL-8B LoRA, **60/60 valid tool calls** on held-out data
  vs GPT-5.1's 58/60.
- **Parts library, 307 → 26,721 parts:** 213k JLC/LCSC candidates filtered by
  KiCad pin/footprint match, stock, rule checks and a per-part test board that has
  to auto-route. Nightly GitHub Action, plus a demand report mined from real prompts.
- **PCB engine:** force-directed placement that never stacks parts, an in-house
  A* router (rip-up, ground fan-out, thermal vias, 4-layer stitching),
  FreeRouting + KiCad DRC, Gerber / Excellon / STEP / KiCad export, and 1,100+ 3D
  part models checked against their pads in CI.
- **Physics:** voxel-FEA topology optimisation took a drone arm from **38.5 g to
  12.0 g (−69%)**. Lattice-Boltzmann airflow preview, aero reshaping (−90% drag on
  a boxy canopy) and an LLM design review grounded in measured facts, ~$0.01 a check.
- **Production:** Docker + Caddy on GCP, backups and disk alerts, subscriptions
  with signed webhooks and nightly reconciliation, an admin dashboard with undo,
  CI with 727 tests and 62 regression guards.
- **AI meeting assistant:** Windows app with dual-channel Deepgram transcription,
  Pinecone RAG over the user's documents and seven OAuth2 integrations (Gmail,
  Calendar, Drive, HubSpot, Salesforce, Slack, Notion).

<sub>Python · TypeScript · React 19 · FastAPI · vLLM · PEFT/QLoRA · CadQuery · KiCad · GCP</sub>

### UPSY Technologies · Software Engineer (AI/ML), Contract · May 2026 – Nov 2026
Education loans and higher-ed ([upsy.in](https://upsy.in)).

- **Sales agent:** real-time agentic assistant (Python, FastAPI, async) with a
  **Qdrant RAG** pipeline, embeddings and long-term memory; Deepgram speech-to-text
  for live call coaching; OAuth2 CRM sync with Salesforce, Zoho and LeadSquared.
- **Loan agent:** multimodal voice agent that joins Meet / Zoom / Teams calls and
  reads the shared screen to guide applicants through lender portals. Streaming
  inference and incremental TTS cut time-to-first-response by ~60%.
- **Phone line:** multilingual loan agent on a real number (Vobiz telephony,
  Sarvam STT/TTS) that detects Hindi, Marathi, Telugu or English by itself, at
  about ₹7.5 per 4-minute call.
- **Document intelligence:** PAN, Aadhaar, ITR and bank statements read with
  Claude / OpenRouter and a Tesseract OCR fallback, with salary-vs-bank-statement
  cross-checks and LLM evals.

<sub>Python · Node.js · FastAPI · Qdrant · Deepgram · Sarvam · Claude · AWS S3</sub>

### Super Sheldon · Full-Stack Developer · Dec 2025 – Feb 2026
- Built [ForceX](https://github.com/eklavya2201/ForceX): file sharing with
  one-time view/download links, expiry, passcodes and sender revocation; atomic
  single-use tokens, hashed links and access audits; watermarked browser viewing
  plus Windows and Android clients that block screenshots.

### Skills
**AI:** LLM agents, tool calling, RAG, multimodal / vision, speech-to-text, OCR,
LLM evals, prompt routing · **Training & serving:** LoRA / QLoRA, PEFT,
Transformers, vLLM, AWQ / FP8, synthetic data, benchmarks · **Languages:**
Python, TypeScript, JavaScript, Java, C#, C/C++, SQL · **Backend:** FastAPI,
Node.js, Spring Boot, .NET, REST, WebSockets, SSE, MCP, OAuth2 · **Data & cloud:**
Qdrant, Pinecone, PostgreSQL, SQLite, GCP (L4 GPUs), AWS, Docker, CI/CD

## The one I'm proudest of

### [breakinggood](https://github.com/eklavya2201/breakinggood) — one command, any URL

<a href="https://github.com/eklavya2201/breakinggood"><img src="assets/breakinggood-terminal.svg" alt="npx breakinggood https://tailwindcss.com" width="100%"/></a>

Give it a GitHub link and it clones the repo, works out the stack, **reads the
dependencies before running them** (install scripts, brand-new packages,
`curl | bash` in hooks), fills in `.env`, installs and opens it in your browser.

Give it a website and it opens the page in your own Chrome, captures screenshots,
DOM, design tokens and every API response, then writes a Vite + React + Tailwind
project that looks the same and fetches data the same way, with a mock server
replaying what the real site sent back.

```bash
npx breakinggood https://github.com/someone/some-app   # clone, check, run
npx breakinggood https://some-website.com              # rebuild as React, run
```

<p>
  <a href="https://www.npmjs.com/package/breakinggood"><img src="https://img.shields.io/npm/v/breakinggood?style=flat-square&color=4ade80&labelColor=0b0f14" alt="npm"/></a>
  <a href="https://github.com/eklavya2201/breakinggood/stargazers"><img src="https://img.shields.io/github/stars/eklavya2201/breakinggood?style=flat-square&color=4ade80&labelColor=0b0f14" alt="stars"/></a>
  <a href="https://github.com/eklavya2201/breakinggood/network/members"><img src="https://img.shields.io/github/forks/eklavya2201/breakinggood?style=flat-square&color=4ade80&labelColor=0b0f14" alt="forks"/></a>
  <a href="https://github.com/eklavya2201/breakinggood/graphs/contributors"><img src="https://img.shields.io/github/contributors/eklavya2201/breakinggood?style=flat-square&color=4ade80&labelColor=0b0f14" alt="contributors"/></a>
  <a href="https://github.com/eklavya2201/breakinggood/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22"><img src="https://img.shields.io/github/issues/eklavya2201/breakinggood/good%20first%20issue?style=flat-square&label=good%20first%20issues&color=4ade80&labelColor=0b0f14" alt="good first issues"/></a>
</p>

Also ships as an MCP server (`breakinggood mcp`), so Claude / Cursor can capture a
site or scan a repo as a tool call. CI runs on Linux, macOS and Windows.
**There are open good-first-issues if you want to help.**

| original | what it wrote |
| --- | --- |
| <img src="https://raw.githubusercontent.com/eklavya2201/breakinggood/main/docs/hn-original.png" alt="Hacker News"/> | <img src="https://raw.githubusercontent.com/eklavya2201/breakinggood/main/docs/hn-clone.png" alt="the clone"/> |

## Other things I've built

<table>
<tr>
<td width="50%" valign="top">

**[TokenMeter](https://github.com/eklavya2201/Token-Meter)** · [live](https://tokenmeter.onrender.com)<br/>
LLM cost router. Scores how hard a prompt is, sends it to the cheapest model
that can handle it, caches repeats. 27.5% cheaper on a mixed benchmark. Drop-in
`/v1/messages` proxy with budget guardrails.<br/>
<sub>Python · FastAPI · SQLite</sub>

</td>
<td width="50%" valign="top">

**[AgentTrace](https://github.com/eklavya2201/AgentTrace)** · [live](https://agenttrace-t8y9.onrender.com)<br/>
Flight recorder for LLM agents. Every LLM call, tool call and decision with
tokens, cost and latency, replayable as a timeline.<br/>
<sub>Python · FastAPI · SQLite</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[InterviewOps](https://github.com/eklavya2201/InterviewOPS)** · [live](https://interviewops.onrender.com)<br/>
AI mock interviewer that grades itself: adaptive technical screens plus an
LLM-as-judge pipeline that audits the interviewer, not just the candidate.<br/>
<sub>Python · FastAPI · LLM evals</sub>

</td>
<td width="50%" valign="top">

**[CricVision](https://github.com/eklavya2201/cricvision)**<br/>
YOLO player and ball detection on cricket footage with a scoreboard UI. Next up:
a hand-labelled dataset and a fine-tune with a real mAP table.<br/>
<sub>Python · YOLOv8 · PyTorch</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[CarbonScope](https://github.com/eklavya2201/CarbonScope)**<br/>
Predicts CO2 emissions from transport and energy use.<br/>
<sub>Flask · scikit-learn · Chart.js</sub>

</td>
<td width="50%" valign="top">

**[monetary-flow](https://github.com/eklavya2201/monetary-flow)**<br/>
Rules-first NSE trading agent, backtested before it's allowed near money.<br/>
<sub>Python</sub>

</td>
</tr>
</table>

---

<sub>[LinkedIn](https://linkedin.com/in/eklavya22) · [x.com/eklavya221](https://x.com/eklavya221) · [dev.to](https://dev.to/eklavya_pandey_163f26590b) · Mumbai</sub>

<sub>If you're stuck getting some repo to run, try `npx breakinggood <url>` and open an issue when it doesn't work. That's how it gets better.</sub>
