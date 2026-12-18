[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2018 — Planificador de Robots de Servicio de Hotel

![logo](assets/logo.svg)

**Robots pequeños, bienvenidas más cálidas.**

## Qué hace

Planifica tareas de robots de servicio de hotel desde demanda, minutos por tarea, encanto del huésped y tiempo de personal ahorrado, clasificando dónde ayudan más.

Formato de entrada: JSON `{"items":[{"name": "...", `requests_per_shift` (Pedidos por turno), `minutes_each` (Minutos cada uno), `guest_delight_pct` (Encanto del huésped (%)), `staff_minutes_saved` (Minutos de personal ahorrados)}]}`. Each item gets a 0–100 score, a level (`strong`/`steady`/`review`), flags, and horas estimadas de robot por turno; the summary reports count, average, best item, items needing attention and total derived.

## Captura de pantalla

![print](assets/print.png)

## Demostración (determinística, sin conexión, datos ficticios)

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
   "name": "Entrega de amenidades en habitación",
   "score": 75.4,
   "level": "strong",
   "derived": 6.9,
   "flags": []
  },
  {
   "name": "Guía conserje en el vestíbulo",
   "score": 68.8,
   "level": "steady",
   "derived": 3.8,
   "flags": []
  },
  {
   "name": "Carrito de equipaje que sigue al huésped",
   "score": 57.7,
   "level": "steady",
   "derived": 5.1,
   "flags": []
  },
  {
   "name": "Rondas de toallas en la piscina",
   "score": 55.2,
   "level": "steady",
   "derived": 5.5,
   "flags": []
  },
  {
   "name": "Patrulla nocturna de pasillos",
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
  "best": "Entrega de amenidades en habitación",
  "caution": 1,
  "total_derived": 24.9
 }
}
```

## Gráfico de notas

![grafico](assets/grafico.svg)

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2018","porta":20180}`
- `GET /api/demo` → demo analysis JSON
- `POST /api/plan` with the input JSON above → analysis JSON

The web UI is fully trilingual (EN/PT/ES selector, preference saved in localStorage, English by default).

## Pruebas

```bash
make check
```

## Privacidad

Local y privado: el servidor escucha solo en 127.0.0.1:20180, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar, cero dependencias.

## Límites honestos

Las notas son estimaciones ponderadas transparentes de las cuatro entradas, no mediciones. Los valores derivados son estimaciones de planificación; valida con datos reales y profesionales cualificados antes de actuar.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
