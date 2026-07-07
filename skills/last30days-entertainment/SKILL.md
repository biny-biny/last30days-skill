---
name: last30days-entertainment
version: "0.1.0"
description: "Research the last 30 days of a Korean movie, drama, or variety show (영화/드라마/예능) - cast reactions, ratings/viewership buzz, streaming-platform chatter - filtered to genuine entertainment relevance. A thin, always-on --entertainment wrapper around /last30days; requires the base last30days skill installed alongside it."
argument-hint: 'last30days-entertainment 선재 업고 튀어 | last30days-entertainment 나혼자산다 | last30days-entertainment 오징어게임 시즌2'
allowed-tools: Bash, Read, Write, AskUserQuestion, WebSearch
homepage: https://github.com/mvanhorn/last30days-skill
repository: https://github.com/mvanhorn/last30days-skill
author: mvanhorn
license: MIT
user-invocable: true
metadata:
  openclaw:
    emoji: "🎬"
    requires:
      env: []
      optionalEnv:
        - SCRAPECREATORS_API_KEY
        - OPENAI_API_KEY
        - XAI_API_KEY
        - OPENROUTER_API_KEY
        - PERPLEXITY_API_KEY
        - PARALLEL_API_KEY
        - BRAVE_API_KEY
      bins:
        - node
        - python3
    files:
      - "scripts/*"
    homepage: https://github.com/mvanhorn/last30days-skill
    tags:
      - research
      - entertainment
      - kdrama
      - korean-variety
      - reddit
      - x
      - youtube
      - streaming
---

# SKILL CONTRACT

This skill is `/last30days` scoped to Korean movies/dramas/variety shows (영화/드라마/예능), with `--entertainment` always forced on. It has **no engine of its own** - `scripts/last30days.py` in this folder is a thin wrapper that forwards to the shared engine under the sibling `last30days` skill and always appends `--entertainment`. If that sibling skill is not installed alongside this one, the wrapper fails with a clear error; do not attempt to work around that by inventing your own research flow.

**Read `{directory containing this file}/../last30days/SKILL.md` in full right now** and follow it verbatim for everything: the stale-clone self-check, Step 0 through Step 2.5, every LAW (badge, no title line, no em-dashes, no section headers, footer pass-through, no raw evidence dump), the synthesis contract, and the "### Entertainment mode (`--entertainment`)" subsection it contains (which documents exactly what forcing this flag does to retrieval and gating - forced Reddit/X/YouTube/TikTok/Instagram, Korean-entertainment-flavored web queries, the business/political relevance gate, and the `# {Title} - Entertainment Buzz` output title convention).

**One substitution, and only one:** wherever the base file says `SKILL_DIR = <absolute path of the directory containing the SKILL.md you just Read>`, use the directory containing **this** file instead (the `last30days-entertainment` skill directory you loaded to get here), NOT the base skill's own directory. This directory's `scripts/last30days.py` is the one that must run - it forwards to the shared engine and injects `--entertainment` automatically, so every `"${SKILL_DIR}/scripts/last30days.py" ...` invocation in the base file's instructions works unmodified once `SKILL_DIR` points here. Do not pass `--entertainment` yourself; the wrapper already adds it, and passing it twice is harmless but unnecessary.

**Deltas on top of the base contract:**

- **Topic is a title, not a person/company/product.** Treat the argument as a Korean movie/drama/variety-show title (or a cast/host name when the user is asking about their current project). Step 0.55's category-peer expansion should check the `korean_drama` / `korean_variety` peers (`r/kdrama`, `r/koreanvariety`, `r/KoreanEntertainment`) in addition to whatever WebSearch resolves directly for the title.
- **Output title.** This is a scoped report like Hiring Signals, not a generic `What I learned:` run. Badge on line 1, blank line 2, then `# {Title} - Entertainment Buzz` on line 3, then the synthesis. Lead with the strongest fan-reaction or rating signal.
- **Do not second-guess the engine's relevance gate.** If a web search result surfaces business/legal/political news about a cast member that the engine's `--entertainment` gate would drop (see the base file's Entertainment mode subsection), do not manually re-include it just because it appeared in your own WebSearch during Step 0.55 - Step 0.55 is for community/handle resolution, not evidence selection.

The output must still distinguish evidence from interpretation (LAW 2). Everything else - argument parsing, save/store behavior, doctor health check, competitor/vs-mode - is identical to `/last30days` and is documented only in the base file to avoid drift between two copies.
