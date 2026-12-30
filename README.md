<img src="assets/header.svg" alt="eklavya pandey - I build tools that make things run" width="100%"/>

I like building the thing between "that looks
interesting" and "it's running on my machine". Most of what's below started as
something I was annoyed by.

**AI engineer who starts from the business problem:** where users drop off, what a
task costs, what slows a team down. Then I build the fix, ship it and measure it.
LLM agents, voice AI, RAG, fine-tuned open models, evals and the product around
them. B.Tech Computer Engineering at Thakur College (TCET), Mumbai, graduating 2028.

<img src="assets/world.svg" alt="My last 12 months of GitHub contributions as a block world: each block is a day, taller means more, water means none" width="100%"/>

<img src="assets/results.svg" alt="Measured results. CAD benchmark: our 14B model 42 of 48, GPT-5.1 35 of 48. Voice agent reply time: 2.3 to 3.4 seconds before, 0.85 to 1.5 after. TokenMeter: 27.5% cheaper on 15 prompts" width="100%"/>

## Experience

### Software Engineer (AI/ML) · Jul 2026 – Present

- **AI loan agent on the phone:** applicants need guidance in their own language, and
  staff time per call is costly. Built a voice agent that detects Hindi, Marathi,
  Telugu or English, collects loan details and answers questions, at about
  **₹7.5 per 4-minute call**.
- **Natural conversation:** long silences made the agent feel broken. Measured every
  stage, then cut reply time from 2.3–3.4 s to **0.85–1.5 s** with sentence streaming,
  speculative generation and spoken acknowledgements.
- **Document checks:** incomplete files waste time and storage. Added a checklist before
  any upload, vision-LLM reading of PAN, Aadhaar, ITR and bank statements with an OCR
  fallback, format validation and income cross-checks.
- **Team CRM:** leads, calls and follow-ups needed one place and a clear owner. Built and
  shipped it beside the existing admin, so nobody's daily work stopped.
- **AI sales assistant:** reps lose selling time typing notes. Live transcription,
  coaching and answers from the company's own documents, then CRM auto-fill for
  Salesforce, HubSpot, Zoho and LeadSquared that a rep approves.

<sub>Node.js · TypeScript · Next.js · PostgreSQL · Prisma · Qdrant · Deepgram · Sarvam · AWS S3</sub>

### Aatreus · Founding Member, AI Engineer · Feb 2026 – Jul 2026
Real-time AI co-pilot for sales calls: [aatreus.com](https://www.aatreus.com)

- **Live call co-pilot:** deals are lost when a rep can't answer on the spot. Co-built a
  Windows and macOS app that transcribes both sides of the call and streams answers from
  the company's own documents.
- **Less work after the call:** lead qualification (BANT), battlecards, follow-up email
  drafts, CRM push and Slack summaries, connected by OAuth2 to Gmail, Calendar, Drive,
  HubSpot, Salesforce, Slack and Notion.
- **Trust and release speed:** wrong advice in a live call costs credibility, so built an
  eval pipeline (golden dataset, format checks, regression gate, word-error-rate
  monitoring) and one-click CI/CD for both installers.

<sub>Electron · C# / ASP.NET Core · Azure OpenAI · Deepgram · Pinecone · Supabase · GitHub Actions</sub>

### Super Sheldon · Full-Stack Developer · Dec 2025 – Feb 2026
- **[ForceX](https://github.com/eklavya2201/ForceX)** · [live](https://force-x-rho.vercel.app):
  once you send a normal file link, you lose control of it. ForceX links open once,
  expire, take a passcode, can be revoked and log every open. Viewers get watermarked
  pages instead of the file, and the Windows and Android clients block screenshots.

<sub>Python · Flask · SQLAlchemy · Kotlin</sub>

### Skills

<img src="assets/skills.svg" alt="Skills as an inventory of blocks: AI, models, code and cloud. The full list is in the text below" width="100%"/>

**AI:** LLM agents, RAG, tool calling, MCP, voice AI (STT/TTS), vision, OCR, LLM evals,
prompt routing, observability · **Training & serving:** LoRA / QLoRA, PEFT,
Transformers, vLLM, AWQ, synthetic data, benchmarks · **Languages & frameworks:**
Python, TypeScript, JavaScript, C#, Java, C++, SQL, FastAPI, Flask, Node.js, Next.js,
React, .NET · **Data & cloud:** PostgreSQL, Redis, SQLite, Qdrant, Pinecone, GCP, AWS,
Docker, CI/CD · **Product:** user journeys, competitor research, unit economics,
pricing, build-vs-buy

## Main project: ANTIHORIZN

**Prompt to product, for hardware.** [Website](https://antihorizn.com) ·
[Live studio](https://app.antihorizn.com) ·
[Use it from Claude, ChatGPT or Cursor](https://antihorizn.com/mcp)

<img src="assets/pipeline.svg" alt="How ANTIHORIZN runs: a mine cart goes from prompt to plan, build and check. If a check fails it goes round the fix loop, then on to files ready to make" width="100%"/>

- **Problem:** a hardware prototype needs separate electronics, CAD and sourcing skills.
  One prompt now produces the 3D model, schematic, PCB, Gerbers, BOM, firmware and the
  parts to buy.
- **Reliability:** a board error means a wasted fabrication run, so the LLM proposes and
  code decides. 100+ schematic, layout and mechanical rules feed a plan → build → check →
  fix loop, with FreeRouting and KiCad for routing and fabrication files.
- **Model cost:** QLoRA fine-tune of Qwen2.5-Coder-14B on 16.5k verified rows. Scored
  **42/48 vs GPT-5.1's 35/48** on our CAD benchmark at about half the cost per part,
  served with vLLM on one L4 GPU.
- **Real parts:** a design only helps if its parts are real, so the library grew from 307
  to **208,000+ parts** through automated pin, footprint and test-board checks.
- **Growth:** an MCP server (40+ tools, OAuth 2.1 sign-in) puts it inside the AI apps
  people already use; freemium pricing, payments, admin dashboard and a global CDN.

<sub>Python · TypeScript · React 19 · FastAPI · vLLM · QLoRA · CadQuery · KiCad · MCP · GCP</sub>

## The open-source one I'm proudest of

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
Teams pay frontier prices for easy prompts. This scores how hard a prompt is, sends
it to the cheapest model that can handle it and caches repeats: 27.5% cheaper on a
15-prompt benchmark. Drop-in `/v1/messages` proxy with per-user budgets.<br/>
<sub>Python · FastAPI · SQLite</sub>

</td>
<td width="50%" valign="top">

**[AgentTrace](https://github.com/eklavya2201/AgentTrace)** · [live](https://agenttrace-t8y9.onrender.com)<br/>
When an agent fails, nobody can see why or what it cost. This records every LLM
call, tool call and decision with tokens, cost and latency, replayable as a
timeline.<br/>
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
