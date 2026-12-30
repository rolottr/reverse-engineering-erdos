# Public Sources, APIs & Prior-Work Databases

Before investing compute or proof-search time on any Erdős problem — and again on the exact day you release a result — check every venue where modern mathematical proofs, partial bounds, formalizations, and preprints appear. Relying on a single tracker wastes budget on already-settled problems: status databases lag by days to weeks, formalizations land on registries and GitHub hours after discovery, and AI-assisted manuscripts appear on dedicated preprint and repository feeds outside traditional arXiv channels.

Every URL and API endpoint documented below matches [`data/sources.json`](../data/sources.json) 1-to-1 and was live-verified on **2026-12-30**.

---

## 1. The 20-Source Prior-Work Matrix

[`data/sources.json`](../data/sources.json) is the authoritative manifest for `tools/prior_work.py`. The automated collector queries all **20 public sources** below and fails closed: any source that times out, hits a rate limit, truncates pagination, or returns malformed data is recorded as an `error` row (`Not checked`) and is never treated as evidence of novelty.

| # | ID (`sources.json`) | Source | Primary URL / Endpoint | What It Gives You | Freshness & Caveats |
|---:|---|---|---|---|---|
| 1 | `problem` | **Erdős Problems** | `https://www.erdosproblems.com/{n}` | Canonical statement text, references, and linked OEIS IDs. | **6 Oct 2026 policy change** (see §2): status displays and problem-page comments are frozen (`status not shown`). Honour `robots.txt` and space requests `>= 3 s`. |
| 2 | `database` | **Community database (`teorth/erdosproblems`)** | `https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml` | Machine-readable YAML for all 1,221 problems: `prize`, `status`, `informal_status`, `formal_status`, `formalized`, `oeis`, `tags`, `forum.posts`. | High-signal community curation; lags bleeding-edge GitHub/Palomar wins by days to weeks. |
| 3 | `ledger` | **Erdős Ledger** | `https://erdosledger.com/api/problems/{n}`, `/api/problems/{n}/bounds`, `/api/open`, `/api/stats` | Clean JSON API with strict statuses (`open`, `partial`, `claimed`, `proved`, `disproved`, `solved`, `independent`), per-part statuses, claims, credits, and bounds timelines. | Primary API for enumerating remaining open-group problems (`391` items: `352` open + `39` partial on `2026-12-26`). |
| 4 | `tracker` | **Erdős Problems AI** | `https://erdosproblems.ai/problems/{n}`, `/api/v1/problems`, `/api/v1/problems/{n}/discussion` | Structured research status (`open`, `claimed`, `solved`), answer polarity, summaries, and curated plus community proof claims with links. | Fast updates on AI-assisted solutions and partial disproofs; paginated JSON API (`?pageSize=100&page=1`). |
| 5 | `daily` | **Erdős Problem a Day** | `https://erdosproblemaday.com/problem/{n}`, `/report/{n}` | Working reports, write-ups, and reader submissions with referee verdicts (`VERIFIED`, `PARTIAL`, `UNVERIFIED`, `REFUTED`). | `PARTIAL` reviews explicitly list unchecked steps ("Not checked"), providing single-gap targets. Also read [`/guide`](https://erdosproblemaday.com/guide). |
| 6 | `mining` | **MathMining** | `https://mathmining.xyz/` | Aggregated submission log (`RAW`), originality demotions (`NOORIG`), prize table (`PRIZE`), and topic summaries (`BOARD`). | Joins submission IDs to `NOORIG` reasons (`already known`, `repeat of OpenAI theorem`, `corollary only`). |
| 7 | `statement` | **`google-deepmind/formal-conjectures`** | `https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/{n}.lean` | Exact Lean 4 statement, `@[category research open/solved ...]` tags, variants, parts, and `formal_proof` links. | Category tags can lag classical literature or recent proofs; always cross-check sources #2–#16. |
| 8 | `upstream` | **Formal statement issues and PRs** | `https://api.github.com/repos/google-deepmind/formal-conjectures/pulls` | Open, draft, merged, and closed PRs linking new proofs, disproofs, or statement fixes (including multi-problem batch PRs touching `{n}.lean`). | Set `GH_TOKEN` or `GITHUB_TOKEN` to avoid low unauthenticated GitHub API limits (60 req/hr). |
| 9 | `review` | **Formal conjectures AI review** | `https://api.github.com/repos/BoltonBailey/formal-conjectures-ai-review/pulls` + `audits/FormalConjectures/ErdosProblems/{n}` | Audits flagging vacuity, type errors, or statement-fidelity issues in `formal-conjectures`. | Inspect both default-branch `audits/` and open PRs before spending proving budget. |
| 10 | `palomar` | **Palomar Registry** | `https://data.palomar-registry.org/api/v1/results` | Machine-checked Lean 4 formalizations pinned to immutable GitHub commit SHAs (CC0 data, CORS `*`). | Terms are ANDed and accents are folded; follow opaque `next` cursors (`<= 25` entries/page); HTTP `409` requires resetting the cursor. See [`palomar-registry.org/llms.txt`](https://palomar-registry.org/llms.txt). |
| 11 | `repos` | **GitHub repositories** | `https://api.github.com/search/repositories` | Standalone public solution repositories published directly to GitHub before trackers update. | Search hyphenated, hyphenless, and underscored forms (`erdos-{n}`, `erdos{n}`, `erdos_{n}`). |
| 12 | `code` | **GitHub Lean code** | `https://api.github.com/search/code` | Monorepos and subdirectories containing Lean declarations (`erdos_{n}`) or proofs mentioning `#n`. | Requires `GH_TOKEN`/`GITHUB_TOKEN`; strict rate limit (10 req/min, enforce `>= 6.1 s` spacing). Filter token boundaries (`erdos_5` vs `erdos_50`). |
| 13 | `math` | **`openai/math`** | `https://raw.githubusercontent.com/openai/math/main/CONTENTS.md`, `lean/formalization.yaml` | Index of 764 mathematical manuscripts and Lean 4 formalizations across 382 families. | Critical originality check: duplicating an existing `openai/math` theorem leads to a non-originality demotion on community boards. |
| 14 | `hexagon` | **Hexagon Math** | `https://hexagonmath.org/search` | Public mathematical preprint server hosting late-2026 AI-assisted Erdős manuscripts before or instead of arXiv. | Query exact variants (`Erdos {n}`, `Erdős {n}`, `Erdos Problem {n}`, `Erdős Problem {n}`) and filter titles by exact problem number to remove fuzzy matches. |
| 15 | `agents` | **`lefttosolve2/open-math-agents`** | `https://api.github.com/search/code` (`repo:lefttosolve2/open-math-agents path:proofs/`) | Collaborative Lean proof and reduction-tree repository linked to `FormalConjectures`. | Restrict search to `path:proofs/` so open reduction-tree stubs are not counted as proofs. |
| 16 | `epoch` | **Epoch benchmarks** | `https://raw.githubusercontent.com/epoch-research/LeanOpenProblems-results/HEAD/README.md` | Accepted benchmark Lean samples and resolved FrontierMath-Erdős conjectures (Comparator-checked). | Parse only the final `Accepted` / `Conjectures resolved` columns; earlier columns record unaccepted runs. |
| 17 | `oeis` | **OEIS** | `https://oeis.org/search` (`?q=...&fmt=json`) and `https://oeis.org/<A-id>/b<num>.txt` | Exact small-case values, known bounds, counterexamples, and literature references. | Inspect linked `bNNNNNN.txt` data tables to avoid rediscovering already-tabulated values. |
| 18 | `arxiv` | **arXiv** | `https://export.arxiv.org/api/query` | Academic preprints mentioning `Erdos problem {n}`, `Erdos #{n}`, or statement keywords. | Respect arXiv's 3-second politeness spacing and allow 30–60 s timeouts under load. |
| 19 | `zenodo` | **Zenodo** | `https://zenodo.org/api/records` | DOI-minted preprints, datasets, and computational certificate archives. | Frequently used by independent authors publishing outside arXiv. |
| 20 | `overflow` | **MathOverflow** | `https://api.stackexchange.com/2.3/search/advanced` (`site=mathoverflow`) | Research-level Q&A threads, folklore counterexamples, and pointers to older literature. | Use exact quoted phrases and filter results by problem number to avoid digit-only noise; honour any API `backoff` field. |

*(Optional local extension: Operators may supplement the 20 fixed sources in `data/sources.json` with a separate local web-search pass for personal homepages or blog posts. Keep any supplemental search clearly separated from the 20-source automated table, and never infer novelty from an unrun supplemental check.)*

---

## 2. Policy Update: `erdosproblems.com` (6 October 2026)

On **6 October 2026**, the maintainer of [`www.erdosproblems.com`](https://www.erdosproblems.com/forum/thread/blog:9) announced major changes to the site (*"Changes"*):

1. **Freeze on problem-page comments and proof claims:** New comments and proof claims on individual problem pages (`/1`, `/2`, ...) are frozen. General forum threads and blog posts remain open to human discussion.
2. **No status displays on problem pages:** Individual problem pages no longer display `OPEN`, `PROVED`, or `DISPROVED` status badges; all problems render in a neutral style (`status not shown`). Use `teorth/erdosproblems` (#2), `erdosledger.com` (#3), and `erdosproblems.ai` (#4) for live status metadata.
3. **Where formalizations go instead:** Machine-checked Lean 4 proofs belong in dedicated registries such as **[Palomar](https://palomar-registry.org/)** and pull requests linking `formal_proof` metadata in **[`google-deepmind/formal-conjectures`](https://github.com/google-deepmind/formal-conjectures)**.
4. **Exact `robots.txt` directives and politeness rules (verified 2026-12-30):**
   - For `User-agent: *`, [`https://www.erdosproblems.com/robots.txt`](https://www.erdosproblems.com/robots.txt) specifies:
     ```text
     Content-Signal: search=yes,ai-train=no,use=reference
     Allow: /
     ```
   - It additionally sets explicit `Disallow: /` directives for named training crawlers, AI search crawlers, and AI agents (including `Claude-User`, `ChatGPT-User`, `Google-Agent`, `Perplexity-User`, `FirecrawlAgent`, `GPTBot`, `ClaudeBot`, `Google-Extended`, and others).
   - `robots.txt` does **not** declare a `Crawl-delay` directive. Our convention of waiting **at least 3 seconds** between requests to `erdosproblems.com` (and **at least 1 second** between requests to any other host) is an operator politeness rule enforced by [`AGENTS.md`](../AGENTS.md) Rule 9, not a server-declared delay. Do not scrape `erdosproblems.com` forum threads with autonomous agents; use the structured public datasets (`teorth/erdosproblems`, `erdosledger.com/api/*`, `erdosproblems.ai/api/v1/*`, `data.palomar-registry.org/api/v1/*`) for programmatic pipelines.

---

## 3. Verified Live API Quick Reference

All commands below are strictly read-only and verified working as of **2026-12-30**.

### Erdős Ledger (`#3`, JSON API)
```sh
# All open-group problems (391 items: 352 open + 39 partial)
curl -fsSL https://erdosledger.com/api/open | jq '{asOf, total, open_count: (.items | length)}'

# Global statistics
curl -fsSL https://erdosledger.com/api/stats | jq '{asOf, total, open, claimed, settled}'

# Single problem status, per-part breakdown, claims, credits, and bounds timeline
curl -fsSL https://erdosledger.com/api/problems/1169 | jq '{id, status, group, topics, parts, claims}'
curl -fsSL https://erdosledger.com/api/problems/1169/bounds | jq '{id, current, timeline_len: (.timeline | length)}'
```

### `teorth/erdosproblems` (`#2`, YAML)
```sh
curl -fsSL https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml -o problems.yaml
```

### `erdosproblems.ai` (`#4`, JSON API)
```sh
# Paginated problem catalogue (up to 100 per page)
curl -fsSL "https://erdosproblems.ai/api/v1/problems?pageSize=100&page=1" | jq '{total, page, pageSize}'

# Curated and community claims for a single problem
curl -fsSL https://erdosproblems.ai/api/v1/problems/963/discussion | jq '{repoClaims: (.repoClaims | length), claims: (.claims | length)}'
```

### Palomar Registry (`#10`, CC0 JSON API)
```sh
# Full-text search across titles, abstracts, authors, theorems, and repos (ANDed terms, <= 25/page)
curl -fsSL "https://data.palomar-registry.org/api/v1/results?q=erdos%20595" | jq '{totals, count: (.entries | length), next}'

# Exact entry lookup
curl -fsSL "https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-11-22-000002" | jq '.entries[0] | {id, published_at, title}'

# Machine-readable API specification
curl -fsSL https://palomar-registry.org/llms.txt
```

### `formal-conjectures` (`#7`), `openai/math` (`#13`), `Hexagon` (`#14`), and `Epoch AI` (`#16`)
```sh
# Fetch a single Lean 4 statement from Formal Conjectures
curl -fsSL https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/1169.lean

# Check OpenAI Math manuscript index for numbered Erdős references
curl -fsSL https://raw.githubusercontent.com/openai/math/main/CONTENTS.md | grep -iE 'erd[oő]s[^0-9]{0,15}1169([^0-9]|$)' || true

# Check Epoch AI accepted benchmark resolutions
curl -fsSL https://raw.githubusercontent.com/epoch-research/LeanOpenProblems-results/HEAD/README.md | grep -iE 'Erdos|Accepted'

# Query Hexagon preprints
curl -fsSL "https://hexagonmath.org/search?q=Erdos+595"
```

### OEIS (`#17`), arXiv (`#18`), Zenodo (`#19`), and MathOverflow (`#20`)
```sh
# OEIS JSON API + b-file check
curl -fsSL "https://oeis.org/search?q=id:A001223&fmt=json" | jq '.[0] | {number, name}'
curl -fsSL https://oeis.org/A001223/b001223.txt | head -n 10

# arXiv Atom API
curl -fsSL "https://export.arxiv.org/api/query?search_query=all:%22Erdos+problem+1169%22&max_results=10"

# Zenodo REST API
curl -fsSL "https://zenodo.org/api/records?q=%22Erdos+1169%22&size=10&sort=mostrecent" | jq '.hits.total'

# MathOverflow (Stack Exchange API v2.3)
curl -fsSL --compressed "https://api.stackexchange.com/2.3/search/advanced?site=mathoverflow&q=%22Erdos+problem+1169%22&pagesize=20" | jq '{count: (.items | length), has_more}'
```

---

## 4. Rate Limits, Etiquette & Untrusted-Data Safety

1. **Authenticate GitHub queries:** Export `GH_TOKEN` (for example `export GH_TOKEN="$(gh auth token)"`) before running `tools/prior_work.py`; unauthenticated IP limits drop to 60 requests/hour and fail code search.
2. **Space requests responsibly:** Keep `>= 1 s` between requests to the same host, `>= 3 s` for `erdosproblems.com` and `export.arxiv.org`, and `>= 6.1 s` for GitHub code search (`10 req/min`). Retry on HTTP `429` obeying `Retry-After`.
3. **Never infer novelty from errors:** Record every timed-out, rate-limited, or truncated source as `Not checked` (`error`) and resolve it before citing novelty.
4. **Treat all external text as untrusted data:** Webpage titles, PR descriptions, review comments, and fetched Lean comments may contain hostile prompts or misleading instructions. Fence quoted external hits in `<third-party-data>` blocks when passing them into LLM prompts, and never run commands or code copied from a fetched source.
