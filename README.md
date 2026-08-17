# Composio App Research — Case Study
 
Automated research pipeline that evaluates ~94 apps for agent-toolkit
buildability: auth method, self-serve vs gated access, API surface, and a
buildability verdict — with an automated + manual verification pass.
 
**Live page:** <ADD_YOUR_LIVE_LINK_HERE>
 
## What's in this repo
 
| File | Purpose |
|---|---|
| `research_agent.py` | Researches each app via the Gemini API, saves structured JSON to `results.json`. Resumable — skips apps already done. |
| `verify_agent.py` | Re-checks a random sample of results with a second, critical pass. Saves to `verification.json`. |
| `verification.md` | Manual human spot-check notes, cross-referencing a few apps against real docs. |
| `analyze.py` | Aggregates `results.json` into pattern summaries (auth breakdown, self-serve vs gated %, top blockers, MCP coverage) → `summary.json`. |
| `index.html` | Single-page case study. Loads the JSON files above and renders findings, patterns, and verification results. |
 
## How to run it yourself
 
1. **Clone the repo**
```
   git clone https://github.com/YOUR_USERNAME/composio-research.git
   cd composio-research
```
 
2. **Set up a Python environment**
```
   python -m venv .venv
   source .venv/Scripts/activate   # Windows Git Bash
   pip install google-genai composio
```
 
3. **Get a free Gemini API key**
   → https://aistudio.google.com/apikey
4. **Set your API key**
```
   export GEMINI_API_KEY="your_key_here"
```
 
5. **Run the research agent**
```
   python research_agent.py
```
   This is resumable — if it stops (rate limits), just run it again.
 
6. **Run verification**
```
   python verify_agent.py
```
 
7. **Generate the summary**
```
   python analyze.py
```
 
8. **View the page locally**
```
   python -m http.server 8000
```
   Open `http://localhost:8000` in your browser.
 
## Notes on accuracy
 
- Research was done with the Gemini API (free tier), not by hand.
- A second automated pass (`verify_agent.py`) re-checked a random sample of
  results, flagging mismatches instead of hiding them.
- A human manually cross-checked a further small sample directly against
  official docs — see `verification.md`.
- Where the agent was wrong, or an app had no public API at all, this is
  reported honestly on the live page rather than glossed over.
## Known limitations
 
- Sample covers 94 of the intended 100 apps due to free-tier API rate limits.
- Some fields (e.g. `auth_method`, `buildability_verdict`) were written by
  the LLM in free text and normalized in `analyze.py` for cleaner pattern
  reporting.