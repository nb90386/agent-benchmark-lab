# Project Research & Scoring

## 10 Candidate Projects

| # | Idea | Recruiter | Technical | Useful | Feasible | UI | Differentiation | Live | Testing | AI | Startup | TOTAL |
|---|------|-----------|-----------|--------|----------|-----|-----------------|------|---------|-----|---------|-------|
| 1 | Agent Benchmark Lab | 9 | 9 | 8 | 7 | 8 | 8 | 7 | 8 | 10 | 8 | 82 |
| 2 | Autonomous QA Auditor | 8 | 8 | 9 | 8 | 7 | 7 | 8 | 8 | 7 | 7 | 77 |
| 3 | AI Knowledge Base / RAG Workbench | 9 | 10 | 9 | 6 | 8 | 9 | 6 | 7 | 10 | 8 | 82 |
| 4 | Real-Time Metrics Dashboard | 8 | 7 | 8 | 8 | 9 | 6 | 8 | 7 | 6 | 8 | 75 |
| 5 | Agentic Workflow Builder | 9 | 9 | 8 | 6 | 9 | 9 | 6 | 7 | 10 | 9 | 82 |
| 6 | AI Voice Studio (like VoiceBox) | 7 | 8 | 7 | 5 | 8 | 5 | 5 | 6 | 8 | 7 | 66 |
| 7 | PDF Intelligence Platform (like Stirling) | 7 | 7 | 8 | 7 | 7 | 4 | 7 | 7 | 7 | 6 | 67 |
| 8 | AI Agent Security Scanner (like SkillSpector) | 8 | 9 | 8 | 7 | 6 | 7 | 6 | 8 | 9 | 7 | 75 |
| 9 | Multi-Agent Orchestration Platform | 9 | 10 | 8 | 5 | 8 | 9 | 5 | 7 | 10 | 9 | 80 |
| 10 | AI-Powered Code Review Agent | 8 | 8 | 9 | 7 | 7 | 6 | 7 | 8 | 9 | 8 | 77 |

## Top 5 Selected (by score + variety)

1. **Agent Benchmark Lab** (82) — AI/LLM focus, high recruiter value
2. **AI Knowledge Base / RAG Workbench** (82) — Full-stack + AI, technically deep
3. **Agentic Workflow Builder** (82) — Visual UI + AI, impressive demos
4. **Autonomous QA Auditor** (77) — Practical, deployable, testing focus
5. **Real-Time Metrics Dashboard** (75) — Full-stack SaaS, polished UI

## Project 1: Agent Benchmark Lab — Selected

### One-sentence pitch
A web app that lets users run and compare different AI agents/prompts/tools on structured tasks, score outputs, store results, and visualize performance.

### Target user
AI engineers, prompt engineers, LLM evaluators, researchers

### Core problem
Comparing AI agents/prompts is hard — no standardized way to run benchmarks, score outputs, and visualize results.

### Key features
- Create benchmark tasks with custom scoring rubrics
- Run multiple agents/prompts against the same task
- Score outputs with custom criteria (accuracy, completeness, style, etc.)
- Visualize results with charts and comparison tables
- Export results as CSV/JSON
- Share benchmarks via public links
- Task templates for common evaluations

### Tech stack
- **Frontend**: Next.js 14 + TypeScript + Tailwind + shadcn/ui
- **Backend**: Next.js API routes + Prisma + SQLite (for simplicity)
- **AI**: OpenAI API (user provides key) + mock mode for demo
- **Charts**: Recharts
- **Testing**: Vitest + Playwright
- **CI**: GitHub Actions
- **Deployment**: Vercel (static) or Cloudflare Worker

### Architecture
```
/app
  /benchmarks     — List/create benchmarks
  /benchmarks/[id] — Run/view results
  /tasks          — Task templates
  /api
    /benchmarks   — CRUD
    /run          — Execute agent runs
    /score        — Score outputs
/prisma
  schema.prisma   — Benchmark, Task, Run, Score models
/components
  /ui             — shadcn components
  /benchmark      — Benchmark-specific components
  /charts         — Visualization components
```

### Data model
- **Benchmark**: id, name, description, rubric (JSON), createdAt
- **Task**: id, benchmarkId, prompt, expectedOutput (optional), metadata
- **Run**: id, taskId, agentName, prompt, output, duration, cost, status
- **Score**: id, runId, criterion, score, maxScore, feedback

### API routes
- GET/POST /api/benchmarks
- GET/PUT/DELETE /api/benchmarks/[id]
- POST /api/benchmarks/[id]/run
- GET /api/benchmarks/[id]/results
- POST /api/score

### UI screens
1. Dashboard — List of benchmarks with stats
2. Create Benchmark — Form with rubric builder
3. Benchmark Detail — Tasks, runs, results table
4. Run Comparison — Side-by-side output comparison
5. Results Dashboard — Charts and export

### Testing plan
- Unit: Scoring logic, data transformations
- Integration: API routes with test database
- E2E: Create benchmark → run → score → export flow

### Deployment
- Cloudflare Worker (static export from Next.js)
- Or Vercel if configured

### Risks
- OpenAI API key required → build mock mode for demo
- Next.js build OOM → use static export or Python backend
- Complex scoring UI → start simple, iterate

### Definition of done
- [ ] Create benchmark with rubric
- [ ] Add tasks to benchmark
- [ ] Run agents against tasks (mock + real)
- [ ] Score outputs
- [ ] View comparison charts
- [ ] Export results
- [ ] Tests pass
- [ ] Deployed live
- [ ] README with screenshots
