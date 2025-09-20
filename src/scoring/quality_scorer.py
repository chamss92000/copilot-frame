"""
6-dimension quality scoring engine for CopilotFrame prompt templates.
Each dimension scores 0–10; templates need ≥35/60 to pass, ≥50 for curation.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict


PASS_THRESHOLD = 35
CURATED_THRESHOLD = 50
MAX_SCORE = 60


@dataclass
class QualityScore:
    clarity: float
    specificity: float
    compliance: float
    reproducibility: float
    business_value: float
    adoption_risk: float

    @property
    def total(self) -> float:
        return (
            self.clarity + self.specificity + self.compliance
            + self.reproducibility + self.business_value + self.adoption_risk
        )

    @property
    def passes(self) -> bool:
        return self.total >= PASS_THRESHOLD

    @property
    def is_curated(self) -> bool:
        return self.total >= CURATED_THRESHOLD

    def to_dict(self) -> Dict[str, float]:
        return {
            "clarity": self.clarity,
            "specificity": self.specificity,
            "compliance": self.compliance,
            "reproducibility": self.reproducibility,
            "business_value": self.business_value,
            "adoption_risk": self.adoption_risk,
            "total": self.total,
            "passes": self.passes,
            "is_curated": self.is_curated,
        }


# ── Heuristic scorers ─────────────────────────────────────────────────────────

def score_clarity(template: str) -> float:
    """Penalise vague imperatives, reward specific action verbs and scope."""
    vague_patterns = [r"\bdo something\b", r"\bhandle\b", r"\bdeal with\b"]
    strong_patterns = [
        r"\bsummarise\b", r"\bextract\b", r"\bclassify\b", r"\blist\b",
        r"\bdraft\b", r"\bgenerate\b", r"\breview\b", r"\bcompare\b",
    ]
    score = 5.0
    for pat in vague_patterns:
        if re.search(pat, template, re.I):
            score -= 1.5
    for pat in strong_patterns:
        if re.search(pat, template, re.I):
            score += 0.8
    sentences = [s.strip() for s in re.split(r"[.!?]", template) if s.strip()]
    if len(sentences) > 1:
        score += 1.0
    return max(0.0, min(score, 10.0))


def score_specificity(template: str) -> float:
    """Reward output format instructions, length constraints, examples."""
    score = 3.0
    if re.search(r"\bformat\b|\bstructure\b|\bbullet\b|\btable\b|\bjson\b", template, re.I):
        score += 2.5
    if re.search(r"\b\d+\s*(word|sentence|bullet|item|paragraph|line)", template, re.I):
        score += 2.0
    if re.search(r"\bexample\b|\bfor instance\b|\be\.g\b", template, re.I):
        score += 1.5
    if re.search(r"\bdo not\b|\bavoid\b|\bexclude\b", template, re.I):
        score += 1.0
    return max(0.0, min(score, 10.0))


def score_compliance(template: str) -> float:
    """Check for regulatory risk signals (PII exposure, opinion on regulated matters)."""
    score = 10.0
    high_risk = [
        r"\bpersonal data\b", r"\bpassword\b", r"\biban\b", r"\bclient name\b",
        r"\brecommend (?:to )?(?:buy|sell|invest)\b",
        r"\bguaranteed return\b", r"\bno risk\b",
    ]
    medium_risk = [
        r"\bassume\b", r"\bI believe\b", r"\bin my opinion\b",
    ]
    for pat in high_risk:
        if re.search(pat, template, re.I):
            score -= 3.0
    for pat in medium_risk:
        if re.search(pat, template, re.I):
            score -= 1.5
    return max(0.0, score)


def score_reproducibility(template: str) -> float:
    """Reward deterministic framing; penalise open-ended creative latitude."""
    score = 5.0
    if re.search(r"\brandom\b|\bany\b|\bwhatever\b", template, re.I):
        score -= 2.0
    if re.search(r"\bstep[- ]by[- ]step\b|\bfollowing (?:the )?steps\b", template, re.I):
        score += 2.0
    if re.search(r"\btemplate\b|\bsame format\b|\bconsistent\b", template, re.I):
        score += 2.0
    if re.search(r"\bgiven the following\b|\busing the data below\b|\bbased on\b", template, re.I):
        score += 1.0
    return max(0.0, min(score, 10.0))


def score_business_value(metadata: dict) -> float:
    """Score based on documented time savings and use-case coverage."""
    score = 5.0
    time_saved_min = metadata.get("estimated_time_saved_minutes", 0)
    if time_saved_min >= 30:
        score += 3.0
    elif time_saved_min >= 10:
        score += 1.5
    if metadata.get("validated_by_business", False):
        score += 2.0
    return max(0.0, min(score, 10.0))


def score_adoption_risk(template: str, metadata: dict) -> float:
    """Higher score = lower risk (reversed: 10 = safe, 0 = dangerous)."""
    score = 8.0
    if metadata.get("requires_human_review", True):
        score += 1.0
    if re.search(r"\bautomatically\b|\bwithout review\b|\bno need to check\b", template, re.I):
        score -= 3.0
    complexity = len(template.split()) / 50
    if complexity > 4:
        score -= 1.0
    return max(0.0, min(score, 10.0))


def score_template(template: str, metadata: dict | None = None) -> QualityScore:
    """Run all 6 dimensions and return a QualityScore."""
    meta = metadata or {}
    return QualityScore(
        clarity=score_clarity(template),
        specificity=score_specificity(template),
        compliance=score_compliance(template),
        reproducibility=score_reproducibility(template),
        business_value=score_business_value(meta),
        adoption_risk=score_adoption_risk(template, meta),
    )
