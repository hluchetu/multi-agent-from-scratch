# Multi-Agent From Scratch

A multi-agent system built from scratch on top of [Sophons](https://github.com/hluchetu/sophons).

Part of the **Architecture Patterns Behind AI Agents** series — read the companion article: [Multi-Agent: Splitting the Work](https://hluchetu.com/articles/agent-patterns-multi-agent).

## What this is

Routing sends a request to one specialist and stops. But some tasks genuinely need more than one specialist — research the facts, then write a clear report. Calculate the numbers, then explain them simply. A single route cannot do this.

This system gives a supervisor access to multiple specialist agents as callable tools. The supervisor reads the request, decides which specialists to call and in what order, and combines their results into a final answer.

1. **Specialists** — focused agents, each with its own system prompt and tools
2. **AgentTool** — wraps each specialist so the supervisor can call it like any other tool
3. **Supervisor** — a Sophons Agent that receives specialist tools and orchestrates the work

## Specialists

| Agent | Model | Tools | Does |
|---|---|---|---|
| `research_agent` | deepseek-reasoner | web_search | Finds current, accurate information |
| `math_agent` | deepseek-chat | none | Solves calculations step by step |
| `writer_agent` | deepseek-chat | none | Turns facts into clear structured answers |

## Architecture

```
User request
     │
     ▼
┌────────────┐
│ Supervisor │  deepseek-reasoner — decides which specialists to call and combines results
└─────┬──────┘
      │  calls specialists as tools (AgentTool)
      ▼
┌─────────────────────────────────────────────┐
│               Specialist Agents             │
│                                             │
│  research_agent — web_search                │
│  math_agent    — step-by-step arithmetic    │
│  writer_agent  — structured writing         │
└─────────────────────────────────────────────┘
```

## How It Differs From Routing

| | Routing | Multi-Agent |
|---|---|---|
| Who decides | A classifier model call | The supervisor via tool calls |
| Can combine specialists? | No — one route per request | Yes — supervisor calls multiple and combines |
| Best for | Clear distinct request types | Tasks that need multiple specialties |

## Models

- **Supervisor**: `deepseek-reasoner` — needs deep reasoning to coordinate multiple specialists
- **research_agent**: `deepseek-reasoner` — chain-of-thought reasoning with web search
- **math_agent**: `deepseek-chat` — fast, precise arithmetic
- **writer_agent**: `deepseek-chat` — fast, focused writing

## Setup

```bash
git clone https://github.com/hluchetu/multi-agent-from-scratch
cd multi-agent-from-scratch
uv sync
```

Copy `.env.example` to `.env` and add your keys:

```bash
cp .env.example .env
```

```env
DEEPSEEK_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
```

## Run

```bash
uv run multi-agent-chat
```

Show model reasoning with:

```bash
uv run multi-agent-chat --thinking
```

## File Structure

```
src/multi_agent_from_scratch/
├── config.py      — API keys and settings
├── agents.py      — builds each specialist agent
├── supervisor.py  — the orchestrator that calls specialist tools
├── main.py        — run_multi_agent()
└── cli.py         — terminal interface
```

## Related

- [Routing Agent From Scratch](https://github.com/hluchetu/routing-agent-from-scratch) — the previous pattern
- [Sophons](https://github.com/hluchetu/sophons) — the agent SDK powering all of them
- [Architecture Patterns Behind AI Agents](https://hluchetu.com/articles/agent-patterns-intro) — the full series
