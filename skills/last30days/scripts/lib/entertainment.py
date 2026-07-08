"""Content-relevance gate for --entertainment mode.

Korean movies/dramas/variety shows share cast/crew names with unrelated news
(an actor's business ventures, lawsuits, political activity). This module
keeps items that are genuinely about the show/entertainment context and
drops items that merely name-match the topic.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import schema

# Deliberately excludes profession-identity words ("actor", "actress", "cast",
# "배우", "주연"/"조연") even though they sound entertainment-flavored: those
# words are exactly what a business/legal headline about the same person also
# uses to identify them (e.g. "actor sues over stock deal"), so including them
# here would defeat the exclusion gate below.
ENTERTAINMENT_CONTEXT_KEYWORDS = frozenset({
    # Korean
    "드라마", "영화", "예능", "방영", "방송", "시청률", "종영", "캐스팅",
    "촬영", "넷플릭스", "왓챠", "티빙", "웨이브", "디즈니플러스",
    "시즌", "에피소드", "줄거리", "결말", "스포일러", "박스오피스", "개봉",
    "관객수", "연기", "예고편", "시상식",
    # English
    "drama", "kdrama", "k-drama", "episode", "season", "finale", "premiere",
    "review", "rating", "viewership",
    "box office", "recap", "spoiler", "trailer", "streaming", "netflix",
    "viu", "disney+", "variety show", "reality show",
})

BUSINESS_POLITICAL_EXCLUSION_KEYWORDS = frozenset({
    "주식", "상장", "공모", "투자", "인수", "소송", "고소", "기소", "재판",
    "부동산", "분양", "국회", "대선", "총선", "후보", "정당",
    "stock", "ipo", "lawsuit", "sues", "indicted", "real estate",
    "investment", "acquisition", "political", "election", "candidate", "merger",
})

# Community sources are already topic-scoped by subreddit/query resolution
# (Step 0.55, expand_*_queries), so ambiguous chatter with no jargon is kept
# by default. Grounding/web search is the noisiest lane -- a plain name search
# easily pulls in unrelated coverage -- so it requires an explicit context hit.
_STRICT_SOURCES = frozenset({"grounding"})


@dataclass(frozen=True)
class EntertainmentVerdict:
    """Keep/drop decision plus which keywords drove it, for gate reporting."""

    keep: bool
    matched_context: frozenset[str]
    matched_exclusion: frozenset[str]


def _matched_keywords(text: str) -> tuple[frozenset[str], frozenset[str]]:
    context = frozenset(keyword for keyword in ENTERTAINMENT_CONTEXT_KEYWORDS if keyword in text)
    exclusion = frozenset(
        keyword for keyword in BUSINESS_POLITICAL_EXCLUSION_KEYWORDS if keyword in text
    )
    return context, exclusion


def evaluate(item: schema.SourceItem, *, source: str) -> EntertainmentVerdict:
    """Full keep/drop verdict, including which keywords matched."""
    text = " ".join(
        filter(None, [item.title, item.snippet, item.body[:500], item.why_relevant])
    ).lower()
    matched_context, matched_exclusion = _matched_keywords(text)
    if matched_exclusion and not matched_context:
        keep = False
    elif matched_context:
        keep = True
    else:
        keep = source not in _STRICT_SOURCES
    return EntertainmentVerdict(
        keep=keep, matched_context=matched_context, matched_exclusion=matched_exclusion,
    )


def is_entertainment_relevant(item: schema.SourceItem, *, source: str) -> bool:
    """True if an item should survive the --entertainment content gate."""
    return evaluate(item, source=source).keep
