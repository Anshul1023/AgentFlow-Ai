from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from app.schemas import RetrievedSource


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9']+")


@dataclass
class KnowledgeChunk:
    source: str
    title: str
    excerpt: str
    term_counts: Counter[str]
    norm: float


class SimpleRetriever:
    def __init__(self, knowledge_dir: Path) -> None:
        self.knowledge_dir = knowledge_dir
        self._chunks = self._load_chunks()

    def search(self, query: str, top_k: int = 3) -> list[RetrievedSource]:
        query_counts = Counter(self._tokenize(query))
        query_norm = math.sqrt(sum(value * value for value in query_counts.values())) or 1.0
        scored: list[tuple[float, KnowledgeChunk]] = []

        for chunk in self._chunks:
            score = self._cosine_similarity(query_counts, query_norm, chunk)
            if score > 0:
                scored.append((score, chunk))

        scored.sort(key=lambda item: item[0], reverse=True)
        results = scored[:top_k] or [(0.0, chunk) for chunk in self._chunks[:top_k]]

        return [
            RetrievedSource(
                source=chunk.source,
                title=chunk.title,
                score=round(score, 4),
                excerpt=chunk.excerpt,
            )
            for score, chunk in results
        ]

    def _load_chunks(self) -> list[KnowledgeChunk]:
        chunks: list[KnowledgeChunk] = []
        for path in sorted(self.knowledge_dir.glob("*.md")):
            raw_text = path.read_text(encoding="utf-8").strip()
            if not raw_text:
                continue

            sections = [section.strip() for section in raw_text.split("\n\n") if section.strip()]
            title = sections[0].replace("#", "").strip() if sections else path.stem.replace("-", " ").title()

            for section in sections[1:] or [raw_text]:
                excerpt = " ".join(section.split())
                tokens = Counter(self._tokenize(excerpt))
                norm = math.sqrt(sum(value * value for value in tokens.values())) or 1.0
                chunks.append(
                    KnowledgeChunk(
                        source=path.name,
                        title=title,
                        excerpt=excerpt,
                        term_counts=tokens,
                        norm=norm,
                    )
                )

        return chunks

    def _cosine_similarity(
        self,
        query_counts: Counter[str],
        query_norm: float,
        chunk: KnowledgeChunk,
    ) -> float:
        dot_product = sum(query_counts[token] * chunk.term_counts[token] for token in query_counts)
        return dot_product / (query_norm * chunk.norm)

    def _tokenize(self, text: str) -> list[str]:
        return [token.lower() for token in TOKEN_PATTERN.findall(text)]
