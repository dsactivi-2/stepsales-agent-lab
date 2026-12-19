# HANDOVER — StepSales-Agent-Lab

Stand: 2026-12-19 · Umfassende Übergabe für Menschen und Coding-Agents.
Projekt: Optimierung des deutschsprachigen StepSales-Telefon-Voice-Agents
(LiveKit Cloud, GPT-Live).

---

## 1. Ziel dieses Projekts
- Den bestehenden StepSales-Agenten **menschlicher** machen (weniger „Roboter"),
  Ausdrucksweise verbessern, besser **zuhören/eingehen**, aber gut und **schlagfertig
  verkaufen**.
- Gesamtes Repo mitprüfen (Prompt, Modell, Stimme, Inbound, Hormone, Wissensbasis).
- Ergebnisse als **Testanruf prüfbar** machen; Änderungen als eine PR pro Thema,
  **erst nach grünen Checks gemergt**.

## 2. Repos, Pfade, Zugänge
- **Arbeitsstand (Lab):** `/Users/activi/stepsales-agent-lab` → GitHub
  **`dsactivi-2/stepsales-agent-lab`** (public). Kopie von
  `~/Downloads/StepSales_v2-main-6` (kein Alt-Git übernommen).
- **Original (Referenz, NICHT anfassen):** `dsactivi-2/StepSales_v2` (Produktion,
  LiveKit-Projekt `stepsalesv2-walghbs5`).
- **`.env`** (im Lab, **gitignored**): `LIVEKIT_URL`, `LIVEKIT_API_KEY`,
  `LIVEKIT_API_SECRET` (Lab-Projekt, Key „stepsales-agent-lab (local tests)"),
  `OPENAI_API_KEY`, `STEPSALES_VARIANT=gptlive`, `STEPSALES_GPTLIVE_BACKEND=inference`.
- **LiveKit-Projekt:** Name `StepSales_LAb`, Alias `stepsales-lab`, ID `p_29eh4t00lgd`,
  Subdomain `stepsales-lab-miuhnmrc`, **Data region us**, **Inference region restriction: ja**.
- **Hormon-Paket:** `/Users/activi/Downloads/voice-hormones-main` = `voice-hormones`
  **v0.3.1** (aus StepSales v2 ausgelagert), Repo `dsactivi-2/voice-hormones`.

## 3. Agent-Architektur (Kurz)
Basis: LiveKit Agents Python 1.8.13, Python 3.13.
- **Zwei Modell-Rollen (GPT-Live = duplex):**
  - **Frontend (voice):** führt das Gespräch. Prompt = `voice_instructions`
    (`agent/src/stepsales_agent/prompts.py`).
  - **Backend (Responses):** denkt + ruft Tools. Prompt = `backend_instructions`
    (`_backend_core`). Backend-Modell: **`gpt-6-luna`** (Default, `DEFAULT_BACKEND_MODEL`).
- **Tool-Calling liegt im Backend/n8n** (Kalender, Angebot, Mail, Zahlung via Stripe,
  `get_packages`, `kanaele_empfehlen` …). Vertrag: `docs/contracts/tools-webhook.md`,
  Implementierung `n8n/workflows/src/agent-tools.ts`.
- **Fakten (Preise/Katalog) nur aus Airtable/Tools** — **kein RAG/Vector** für Fakten.
- **Hormon-Modul** (`agent/src/stepsales_agent/hormones.py`, inline): optional,
  Standard **aus**; im Web-Test per `STEPSALES_WEB_TEST_HORMONES=true`.
- **Stimme:** `marin` (bewusst unverändert, 1:1-Vergleich).
- **Modell-ID:** `DEFAULT_MODELS["gptlive"] = "openai/gpt-live-1.1"`.

## 4. Was gebaut / gemergt wurde (Lab)
| # | Thema | Status |
|---|---|---|
| — | Baseline-Kopie + Optimierungs-Brief (`docs/review/optimierungs-brief.md`) | gemergt |
| #2 | Frontend-Prompt auf OpenAI-GPT-Live-Gerüst: `Backchannel`/`Interruption`/`Delegation` policy + Frage/Statement-Balance | gemergt |
| #3 | Opener entkrampft (`OPENING_NUDGE`/`INBOUND_NUDGE`, kein „nicht warten") | gemergt |
| #4 | Verkauf/Schlagfertigkeit: Beispiel-Turns (anerkennen→umdeuten→Frage), Nutzen-vor-Preis | gemergt |
| #5 | Backend-Modell `gpt-6-luna` als Default | gemergt |
| #7 | Inbound-Einstieg wärmer | gemergt |
| #15 | **Fix:** GPT-Live **1.1 über `inference.DuplexModel`** (statt OpenAI-Plugin = älteres Modell) | gemergt |
| #2-Rest | `speech_eagerness` | **blockiert** (LiveKit-Plugin reicht es nicht durch) |

Issues 1–9 im Lab-Repo; Regeln/Checks siehe §6.

## 5. Wichtige Befunde & Entscheidungen
- **GPT-Live 1.1 läuft über die OpenAI Live-API (`v1/live/sessions`), WebRTC** — nicht Realtime.
- **LiveKit-Doku (verifiziert `lk docs`, Doppelt-Check der Seiten):**
  - `openai/gpt-live-1.1` ist in **LiveKit Inference**; **kein EU-Endpunkt**.
  - **String-Descriptor für 1.1 geht nicht** → `inference.DuplexModel(model="openai/gpt-live-1.1")`.
  - Das **OpenAI-Plugin** (`openai.realtime.GPTLiveModel`) nutzt sonst das **ältere GPT-Live**.
- **OpenAI-Docs (GPT-Live 1.1):** Detailregeln + Tool-Workflows gehören ins **Backend-Prompt**;
  Frontend = kurze Persona + Policies. Pflicht-Policies: Backchannel/Interruption/Delegation.
- **Graphify = Code-Graph** (nicht der Themen-Graph); für Wiki-Themen `voice-wiki`/`voicewiki.py`.
- **RAG/Vector:** nur für Nicht-Fakten (Einwand-Skripte/Branchenkontext); Fakten bleiben Airtable.
- **Hormon-Repo `voice-hormones` v0.3.1:** vollständig/reif (Kern + Adapter je Modell + Profil;
  docs, tests inkl. Golden-Abgleich StepSales v2, benchmark, hermes-Integration, marketplace).
  **Empfehlung:** als Paket einbinden statt inline `hormones.py`.

## 6. Regeln & Arbeitsweise (verbindlich)
- **Eine Änderung pro PR** (Lab-Repo). **Erst wenn die GitHub-Checks grün sind, mergen** —
  mechanisch erzwungen durch Ruleset **`protect-main-lab`** (PR nötig; Pflicht-Checks:
  „Tests und ruff (agent, n8n-Code-Nodes)", „Code-Prüfung (ruff, Regelgruppe S)",
  „Secret-Scan (gitleaks)", „Abhängigkeiten (pip-audit, npm audit)"; kein Force-Push).
- **Tests lokal:** `cd agent && uv run pytest` · `uv run ruff check src tests`.
- **Deploy nur über die Lab-Config**, nie die Original-`livekit.toml` (§8).
- **Debug: max 3 Loops, dann Eskalation an den Owner.**
- Secrets nie ausgeben; `.env` bleibt gitignored.

## 7. Deployment (LiveKit Cloud, Lab)
- **Config: `agent/livekit.lab.toml`** → `subdomain = "stepsales-lab-miuhnmrc"`.
- **Agent:** ID **`CA_QQwo5ddXv5pc`**, Region **us-east**, Deployment **production**.
- **Secrets am Agent:** `STEPSALES_VARIANT=gptlive`, `STEPSALES_GPTLIVE_BACKEND=inference`,
  `STEPSALES_WEB_TEST=true`, `STEPSALES_WEB_TEST_HORMONES=true` (Hormone im Web-Test **an**).
- **Web-Test:** LiveKit-Dashboard → Agents → Agent Console:
  `https://cloud.livekit.io/projects/d_stepsales-lab-miuhnmrc/agents/console?agentName=stepsales-gptlive&autoStart=false`
  Fiktiver Lead „TEST Musterbau GmbH", simulierte Tools, nichts wird gespeichert.

## 8. Fallstricke (wichtig)
- **`agent/livekit.toml` zeigt auf PRODUKTION** (`stepsalesv2-walghbs5`, Agent `CA_hsZnEzmbGUk9`).
  Niemals damit deployen → **immer `--config livekit.lab.toml`**.
- **`lk`-Befehle ohne `--config livekit.lab.toml`** scheitern („project does not match agent
  subdomain"), weil die Original-`livekit.toml` im cwd liegt.
- **Region-Code:** `us` ist ungültig; für dieses Projekt passt **`us-east`**.
- **OpenAI-Key:** der Umgebungs-Key war 401; der gültige kam über `.env` (manuell gepflegt).
- **1.1 ohne EU-Endpunkt:** Region-Restriction beachten; `us-east` funktioniert.

## 9. Offene Punkte / Roadmap (priorisiert)
1. **`voice-hormones`-Paket v0.3.1 einbinden** (statt inline `hormones.py`):
   `uv add "voice-hormones @ git+https://github.com/dsactivi-2/voice-hormones@v0.3.1"`,
   `install("recruiting_de", model="openai/gpt-live-1.1", enabled=…)`,
   `kit.voice_instructions`, `kit.tools`, `kit.bind(agent)`, `kit.backend_instructions`.
2. **Verifizieren, dass wirklich 1.1 läuft:** `STEPSALES_MODEL=openai/gpt-live-1.1` als Secret,
   Modell an einer Log-/Event-Zeile prüfen; Latenz messen.
3. **SDK/Python prüfen/aktualisieren:** `livekit-agents~=1.8.13` → aktuelle Fassung; Dockerfile
   (`uv:python3.13-bookworm-slim`) prüfen.
4. **Hormon-Repo-Tiefenanalyse:** `docs/EINBAU.md/MODELLE.md/ADAPTER.md/PROFIL.md` + `src`/`tests`
   lesen → Andocken an `DuplexModel`, Token-Budget (≤500), Profil `recruiting_de` vs StepSales.
5. #1 Baseline-Testlauf (Szenario B01/B03 aus `docs/testing/SCENARIOS.md`), #6 Stimme (`marin`
   bleibt), #9 RAG/Vector (Nicht-Fakten), #2-Rest (`speech_eagerness`, blockiert).

## 10. Befehle (Kurz)
```bash
# Tests
cd agent && uv run pytest && uv run ruff check src tests

# Deploy (Lab!)
lk agent deploy --config livekit.lab.toml -y
# Modell-/Secrets ändern (startet Agent neu)
lk agent update-secrets --config livekit.lab.toml -y --secrets STEPSALES_MODEL=openai/gpt-live-1.1
# Logs
lk agent logs --config livekit.lab.toml
```

## 11. Nächster konkreter Schritt
Zuerst **Punkt 9.1** (Hormon-Paket einbinden) → PR → Checks abwarten → `lk agent deploy
--config livekit.lab.toml` → H01/H02 im Web-Test prüfen. Danach 9.2 (1.1 verifizieren).
