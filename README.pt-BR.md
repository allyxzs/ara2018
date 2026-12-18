[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2018 — Planejador de Robôs de Serviço de Hotel

![logo](assets/logo.svg)

**Robôs pequenos, boas-vindas mais calorosas.**

## O que faz

Planeja tarefas de robôs de serviço de hotel a partir de demanda, minutos por tarefa, encantamento do hóspede e tempo de equipe economizado, ranqueando onde robôs ajudam mais.

Formato de entrada: JSON `{"items":[{"name": "...", `requests_per_shift` (Pedidos por turno), `minutes_each` (Minutos cada), `guest_delight_pct` (Encantamento do hóspede (%)), `staff_minutes_saved` (Minutos de equipe economizados)}]}`. Each item gets a 0–100 score, a level (`strong`/`steady`/`review`), flags, and horas estimadas de robô por turno; the summary reports count, average, best item, items needing attention and total derived.

## Captura de tela

![print](assets/print.png)

## Demonstração (determinística, offline, dados fictícios)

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
   "name": "Entrega de amenidades no quarto",
   "score": 75.4,
   "level": "strong",
   "derived": 6.9,
   "flags": []
  },
  {
   "name": "Guia concierge no saguão",
   "score": 68.8,
   "level": "steady",
   "derived": 3.8,
   "flags": []
  },
  {
   "name": "Carrinho de bagagem que segue o hóspede",
   "score": 57.7,
   "level": "steady",
   "derived": 5.1,
   "flags": []
  },
  {
   "name": "Rondas de toalhas na piscina",
   "score": 55.2,
   "level": "steady",
   "derived": 5.5,
   "flags": []
  },
  {
   "name": "Patrulha noturna de corredores",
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
  "best": "Entrega de amenidades no quarto",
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

## Testes

```bash
make check
```

## Privacidade

Local e privado: o servidor escuta só em 127.0.0.1:20180, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências.

## Limites honestos

As notas são estimativas ponderadas transparentes das quatro entradas, não medições. Valores derivados são estimativas de planejamento; valide com dados reais e profissionais qualificados antes de agir.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
