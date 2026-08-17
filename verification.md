# Manual Verification Notes

Sample of apps manually checked against real documentation.

## Automated Verification (Gemini self-critique pass)
- Sample size: 14 apps
- Correct: 13 (92.8%)
- Incorrect: 1 (Pumble — auth method and API surface were wrong; agent assumed
  full REST API access, but Pumble only supports Incoming/Outgoing Webhooks,
  no general-purpose REST API for reading workspace data)

## Manual Human Spot-Check
(Pick 3-5 apps below, open their evidence_url, compare to results.json)

### App 1: [name]
- Docs checked: [URL]
- Agent said: [auth method / self-serve-gated from results.json]
- Actual: [what you found]
- Match: Yes/No

### App 2: [name]
- Docs checked:
- Agent said:
- Actual:
- Match:

### App 3: [name]
- Docs checked:
- Agent said:
- Actual:
- Match:

## Summary
- Total manually checked: X
- Correct: X
- Accuracy: X%
- Combined accuracy (auto + manual): X%