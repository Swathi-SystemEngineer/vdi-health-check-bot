# VDI Health Check Bot

A Python health-check tool for simulated virtual desktop sessions. It converts session metrics into a concise support report with likely causes and next actions.

## Checks

- CPU and memory pressure
- Connection latency
- User profile load failures
- Disconnected or unavailable sessions

## Run

```powershell
python health_check.py sample_sessions.json
```

The JSON data is fictional. The project uses only the Python standard library.
