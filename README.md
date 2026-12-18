[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2018 — Hotel Service Robot Planner

![logo](assets/logo.svg)

**Small robots, warmer welcomes.**

## What it does

Plans hotel service robot tasks from demand, minutes per task, guest delight and staff time saved, ranking where robots help most.

Input format: JSON `{"items":[{"name": "...", `requests_per_shift` (Requests per shift), `minutes_each` (Minutes each), `guest_delight_pct` (Guest delight (%)), `staff_minutes_saved` (Staff minutes saved)}]}`. Each item gets a 0–100 score, a level (`strong`/`steady`/`review`), flags, and estimated robot hours per shift; the summary reports count, average, best item, items needing attention and total derived.

## Screenshot

![print](assets/print.png)

## Demo (deterministic, offline, fictional data)

```bash
./bin/ara2018 demo
./bin/ara2018 plan exemplo/items.json
./bin/ara2018 grafico assets/grafico.svg
./bin/ara2018 serve   # http://127.0.0.1:20180
./bin/ara2018 --version
```

```json
{
 "agent": "ara2018",
 "date": "2026-12-18",
 "items": [
  {
   "name": "Room amenity delivery",
   "score": 75.4,
   "level": "strong",
   "derived": 6.9,
   "flags": []
  },
  {
   "name": "Lobby concierge guide",
   "score": 68.8,
   "level": "steady",
   "derived": 3.8,
   "flags": []
  },
  {
   "name": "Luggage follow-me cart",
   "score": 57.7,
   "level": "steady",
   "derived": 5.1,
   "flags": []
  },
  {
   "name": "Pool towel rounds",
   "score": 55.2,
   "level": "steady",
   "derived": 5.5,
   "flags": []
  },
  {
   "name": "Night corridor patrol",
   "score": 35.5,
   "level": "review",
   "derived": 3.6,
   "flags": [
    "review"
   ]
  }
 ],
 "summary": {
  "count": 5,
  "average": 58.5,
  "best": "Room amenity delivery",
  "caution": 1,
  "total_derived": 24.9
 }
}
```

## Score chart

![grafico](assets/grafico.svg)

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2018","porta":20180}`
- `GET /api/demo` → demo analysis JSON
- `POST /api/plan` with the input JSON above → analysis JSON

The web UI is fully trilingual (EN/PT/ES selector, preference saved in localStorage, English by default).

## Tests

```bash
make check
```

## Privacy

Local and private: the server binds only to 127.0.0.1:20180, no external network, no CDN, no telemetry, standard library only, zero dependencies.

## Honest limits

Scores are transparent weighted estimates from the four inputs, not measurements. Derived values are planning estimates; validate with real data and qualified professionals before acting.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
