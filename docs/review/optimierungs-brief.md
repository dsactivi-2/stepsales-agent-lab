# Optimierungs-Brief (Arbeitsgrundlage)

Stand: 2026-12-19 · Kopie von `Downloads/StepSales_v2-main-6` · Freigabe: freies Arbeiten im
Lab-Repo; Push **nur** auf das neue Repo. Die Repo-Regeln (AGENTS.md, ADRs, CHANGE-RULES)
gelten hier als **aufhebbar**, wenn ein Ergebnis ohne sie besser wird.

## Ziel
- Agent **menschlicher** (weniger Roboter), bessere Ausdrucksweise, versteht den Kunden und
  **geht auf ihn ein**. Verkauft gut und **schlagfertig**.
- Befund des Owners: „weniger Verkäufer, mehr Roboter" und „nur Fragen, Fragen, Fragen".
- Gesamtes Repo mitprüfen; **Hormon-Modul** und alles Auffällige.
- **Wissensbasis** prüfen (RAG/Vector/Katalog/Produkt/Preise) und ggf. empfehlen.
- **Inbound** gleichwertig bewerten (bisher offen).

## Ist-Stand (aus dem Code gelesen)
- **GPT-Live 1.1**, direkt über OpenAI, **duplex** (Frontend + Backend) — `models.build_llm`.
  → klassisches Turn-Taking/Endpointing-Tuning **entfällt** (duplex).
- **Frontend-Prompt** = `voice_instructions` (Rolle, Ton, Ablauf, Einwände, Ende).
  **Backend-Prompt** = `backend_instructions` (delegierte Werkzeuge, Regeln). Gemini = combined.
- **Fakten nur über Tools** aus n8n/Airtable (`get_packages`, `kanaele_empfehlen`); **kein RAG, kein Vector**.
- **VAD** silero; **keine** expliziten Turn-/Interrupt-Optionen (`AgentSession` nur llm/vad/userdata).
- **Hormon-Modul** optional (`hormones.py`, Standard aus), Wortlaut = Entwurf.
- **Stimme** Default `marin` (`config.DEFAULT_VOICES["gptlive"]`).

## Kernbefunde (Ursachen „Roboter / nur Fragen")
1. **Fragen-Last im Prompt:** „Immer nur eine Frage pro Antwort" + Ablauf = Fragekette.
2. **Scripted Opener:** `OPENING_NUDGE` („nichts ankündigen, nichts delegieren, nicht warten").
3. **Reaktions-Turns fehlen:** Füllwörter „höchstens selten", Backchannels „nie wiederholt".
4. **Backend-Modell + Backend-Prompt** unbewertet; Backend-Default = SDK (Kommentar: `gpt-5.6-luna`).
5. **Inbound** unbewertet.

## Empfehlungen (Vorschlag, je eine eigene PR)
| # | Bereich | Was | Wo |
|---|---|---|---|
| A | Frontend-Ton | Regel „nicht jeder Turn endet mit Frage"; erst spiegeln/zuordnen, dann fragen | `prompts.py` |
| B | Verkauf/Schlagfertigkeit | 3–4 Beispiel-Turns (anerkennen → umdeuten → Frage), Nutzen-vor-Preis | `prompts.py` + `strategies.py` |
| C | Opener | Nudge erlaubt kurzes natürliches Reagieren vor dem Skript | `main.py` |
| D | Backend-Modell | beste Option + Setup prüfen (OpenAI-Docs), `STEPSALES_GPTLIVE_BACKEND_MODEL` | `config.py`, LiveKit-Secrets |
| E | Backend-Prompt | Werkzeug-Regeln/Klarheit für das Backend-Modell schärfen | `prompts.py` (`_backend_core`) |
| F | Stimme | `marin` prüfen (Frau? Klang?), Hörtest, ggf. Alternative (callcenter-/verkaufsnah, aber menschlich) | `config.py`, `STEPSALES_VOICE` |
| G | Inbound | Einstieg, Zuordnung, Strategie gleichwertig optimieren | `inbound.py`, `prompts.py` |
| H | Hormon-Modul | Trigger-Schwelle, `MAX_HINTS`, Wortlaut | `hormones.py` |

## Wissensbasis
Ist: **Tools/Airtable** (bewusst, keine erfundenen Preise). Offene Entscheidung, ob ein
**RAG/Vector** für **Nicht-Fakten** (Einwand-Skripte, Branchen-/Katalogkontext) sinnvoll ist —
Preise/Produkte bleiben in Airtable.

## Soniox-Wiki — Nutzen
Hilft für **Voice-Agent-Design-Prinzipien** (Telefonie/μ-law, Endpointing, Tool-Calling), **nicht**
für StepSales-Produkte/Preise/Inbound. Für dieses Repo **sekundär**; im Voice-Wiki-Test hat der
Agent den Graphen genutzt, aber der Bezug hier ist gering.

## Roadmap / Issues (Reihenfolge)
1. **Baseline:** Testlauf + Szenario festhalten (sonst kein Vorher-Nachher).
2. **A** Frontend-Ton/Fragen-Last.
3. **C** Opener.
4. **B** Verkauf/Schlagfertigkeit.
5. **D/E** Backend-Modell + Backend-Prompt.
6. **F** Stimme.
7. **G** Inbound.
8. **H** Hormon-Modul.

## Offen / nächster Schritt
- Backend-Modell: beste Option + Setup gegen **OpenAI-Docs** verifizieren.
- Stimme `marin`: verifizieren (Frau? Klang?), Hörtest.
- Grundsatzentscheidung **RAG/Vector**: ja/nein und wofür.
- GitHub-Issues anlegen und obige Reihenfolge als `ebene:`-Labels abbilden.
