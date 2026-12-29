"""
CareerPath AI - Machine Learning Career Recommendation Engine

Uses NumPy, Pandas, and Scikit-learn (Cosine Similarity + TF-IDF Vectorization)
to compute deterministic, explainable, weighted career match scores:
    - Skills:             35%
    - Interests:          25%
    - Education:          15%
    - Assessment Traits:  15%
    - Career Preferences: 10%
"""
from typing import Dict, List, Any, Tuple
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer


WEIGHTS = {
    "skills": 0.35,
    "interests": 0.25,
    "education": 0.15,
    "assessment": 0.15,
    "preferences": 0.10,
}

TRAIT_DIMENSIONS = [
    "logical_thinking",
    "creativity",
    "technical_interest",
    "communication",
    "leadership",
    "problem_solving",
    "analytical_skills",
    "teamwork",
]

DEGREE_KEYWORDS = {
    "computer science": ["cs", "computer", "software", "cse", "it", "information technology", "computing", "mca", "bca", "b.tech", "b.e"],
    "data": ["data", "statistics", "math", "mathematics", "analytics", "ai", "machine learning", "artificial intelligence", "science"],
    "engineering": ["engineering", "electronics", "electrical", "mechanical", "ece", "eee", "b.tech", "b.e"],
    "business": ["business", "bba", "mba", "commerce", "economics", "finance", "management", "marketing", "b.com"],
    "design": ["design", "b.des", "m.des", "arts", "fine arts", "graphic", "ui", "ux", "multimedia", "animation", "visual"],
    "education": ["education", "b.ed", "m.ed", "teaching", "arts", "science", "humanities", "psychology", "literature"],
    "cyber": ["cyber", "security", "network", "computer", "information", "it", "cs"],
}


def _normalize_cgpa(cgpa: float, scale: str) -> float:
    if cgpa is None or cgpa <= 0:
        return 0.65  # neutral baseline when missing
    scale_val = 10.0
    if scale and "4" in str(scale):
        scale_val = 4.0
    elif scale and ("100" in str(scale) or "%" in str(scale)):
        scale_val = 100.0
    elif cgpa > 10:
        scale_val = 100.0
    elif cgpa <= 4.0 and scale == "4.0":
        scale_val = 4.0
    return float(np.clip(cgpa / scale_val, 0.0, 1.0))


def _safe_cosine(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    na = np.linalg.norm(vec_a)
    nb = np.linalg.norm(vec_b)
    if na == 0 or nb == 0:
        return 0.0
    return float(np.clip(cosine_similarity(vec_a.reshape(1, -1), vec_b.reshape(1, -1))[0][0], 0.0, 1.0))


def _compute_skills_score(
    user_skills: Dict[str, int],
    user_prog_langs: List[str],
    career_skills: List[Dict[str, Any]],
) -> Tuple[float, List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    Combines weighted cosine similarity across required career skills
    with weighted coverage ratio of proficiency vs required level.
    """
    if not career_skills:
        return 0.5, [], [], []

    # Merge explicit skill map with mentioned programming languages (baseline level 3)
    effective_skills = {k.lower().strip(): v for k, v in user_skills.items()}
    for lang in user_prog_langs:
        key = lang.lower().strip()
        if key and key not in effective_skills:
            effective_skills[key] = 3

    all_skill_names = sorted(
        list(set([cs["name"].lower().strip() for cs in career_skills]) | set(effective_skills.keys()))
    )
    if not all_skill_names:
        return 0.5, [], [], []

    career_vec = np.zeros(len(all_skill_names), dtype=float)
    user_vec = np.zeros(len(all_skill_names), dtype=float)
    skill_idx = {name: i for i, name in enumerate(all_skill_names)}

    matched = []
    missing = []
    to_improve = []

    weighted_coverage = 0.0
    total_importance = 0.0

    for cs in career_skills:
        sname = cs["name"]
        skey = sname.lower().strip()
        imp = float(cs.get("importance", 0.8))
        req_lvl = int(cs.get("required_level", 3))
        total_importance += imp

        career_vec[skill_idx[skey]] = imp * (req_lvl / 5.0)
        u_lvl = effective_skills.get(skey, 0)
        user_vec[skill_idx[skey]] = min(u_lvl / 5.0, 1.0) * imp

        if u_lvl > 0:
            ratio = min(u_lvl / max(req_lvl, 1), 1.0)
            weighted_coverage += imp * ratio
            entry = {
                "skill": sname,
                "user_level": u_lvl,
                "required_level": req_lvl,
                "importance": round(imp, 2),
                "category": cs.get("category", "technical"),
            }
            if u_lvl >= req_lvl:
                matched.append(entry)
            else:
                matched.append(entry)
                to_improve.append(entry)
        else:
            missing.append({
                "skill": sname,
                "user_level": 0,
                "required_level": req_lvl,
                "importance": round(imp, 2),
                "category": cs.get("category", "technical"),
            })

    # Include extra user skills in user vector mildly so cosine reflects breadth realistically
    for skey, lvl in effective_skills.items():
        if user_vec[skill_idx[skey]] == 0:
            user_vec[skill_idx[skey]] = (lvl / 5.0) * 0.2

    coverage_ratio = (weighted_coverage / total_importance) if total_importance > 0 else 0.0
    cos_sim = _safe_cosine(user_vec, career_vec)

    # Blend coverage (70%) and cosine similarity (30%) for intuitive yet ML-driven scoring
    combined = float(np.clip(0.70 * coverage_ratio + 0.30 * cos_sim, 0.0, 1.0))

    # If user hasn't added any skills yet, return neutral low baseline (0.18) rather than 0
    if not effective_skills:
        combined = 0.15

    # Sort missing by importance desc
    missing.sort(key=lambda x: x["importance"], reverse=True)
    matched.sort(key=lambda x: x["importance"], reverse=True)
    to_improve.sort(key=lambda x: x["importance"], reverse=True)

    return combined, matched, missing, to_improve


def _compute_interests_score(
    user_interests: Dict[str, int],
    career_interest_tags: List[str],
    career_category: str,
) -> float:
    if not career_interest_tags:
        return 0.5
    if not user_interests:
        return 0.25

    u_norm = {k.lower().strip(): v for k, v in user_interests.items()}
    c_tags = [t.lower().strip() for t in career_interest_tags]

    # Build aligned vectors over union of tags
    vocab = sorted(list(set(u_norm.keys()) | set(c_tags)))
    u_vec = np.array([u_norm.get(v, 0) / 5.0 for v in vocab], dtype=float)
    c_vec = np.array([1.0 if v in c_tags else 0.0 for v in vocab], dtype=float)

    cos = _safe_cosine(u_vec, c_vec)

    # Direct weighted overlap ratio
    hit_weight = sum(u_norm.get(t, 0) / 5.0 for t in c_tags)
    overlap = hit_weight / max(len(c_tags), 1)

    # Category keyword bonus if user explicitly interested in category name
    cat_lower = career_category.lower()
    cat_bonus = 0.08 if any(k in cat_lower or cat_lower in k for k in u_norm.keys()) else 0.0

    return float(np.clip(0.55 * overlap + 0.45 * cos + cat_bonus, 0.0, 1.0))


def _compute_education_score(
    degree: str,
    department: str,
    education_level: str,
    cgpa: float,
    cgpa_scale: str,
    fav_subjects: str,
    preferred_degrees: List[str],
    career_title: str,
    career_category: str,
) -> float:
    academic_text = " ".join([
        degree or "",
        department or "",
        fav_subjects or "",
    ]).lower().strip()

    pref_list = [p.lower().strip() for p in (preferred_degrees or [])]
    deg_match = 0.45  # baseline if info missing

    if academic_text:
        hits = 0
        for pref in pref_list:
            tokens = [t for t in pref.split() if len(t) > 1]
            if pref in academic_text or any(t in academic_text for t in tokens):
                hits += 1
        if hits > 0:
            deg_match = min(0.65 + 0.15 * hits, 1.0)
        else:
            # Check broader degree family mapping
            cat_l = (career_category + " " + career_title).lower()
            matched_family = False
            for fam, keywords in DEGREE_KEYWORDS.items():
                if fam in cat_l and any(kw in academic_text for kw in keywords):
                    matched_family = True
                    break
            deg_match = 0.72 if matched_family else 0.35

    # Education level factor
    edu_l = (education_level or "").lower()
    edu_factor = 0.75
    if any(w in edu_l for w in ["phd", "doctor"]):
        edu_factor = 1.0
    elif any(w in edu_l for w in ["master", "m.tech", "m.sc", "mba", "mca", "post"]):
        edu_factor = 0.95
    elif any(w in edu_l for w in ["bachelor", "b.tech", "b.e", "b.sc", "bca", "bba", "undergrad", "college"]):
        edu_factor = 0.85
    elif any(w in edu_l for w in ["diploma", "high school"]):
        edu_factor = 0.65

    cgpa_norm = _normalize_cgpa(cgpa, cgpa_scale)
    # 60% degree relevance + 20% education level + 20% academic performance
    return float(np.clip(0.60 * deg_match + 0.20 * edu_factor + 0.20 * cgpa_norm, 0.0, 1.0))


def _compute_assessment_score(
    user_traits: Dict[str, float],
    soft_skill_levels: Dict[str, int],
    career_traits: Dict[str, float],
) -> float:
    # Build user trait vector on normalized 0..1 scale
    u_vals = []
    c_vals = []

    has_assessment = bool(user_traits)
    for dim in TRAIT_DIMENSIONS:
        c_val = float(career_traits.get(dim, 0.6))
        c_vals.append(c_val)

        if has_assessment and dim in user_traits:
            # assessment_summary stores 0..100
            raw = float(user_traits[dim])
            u_val = raw / 100.0 if raw > 1.0 else raw
        else:
            # Fallback to self-rated profile soft skill sliders (1..5)
            mapping = {
                "communication": soft_skill_levels.get("communication_level", 3),
                "leadership": soft_skill_levels.get("leadership_level", 3),
                "problem_solving": soft_skill_levels.get("problem_solving_level", 3),
                "analytical_skills": soft_skill_levels.get("analytical_level", 3),
                "logical_thinking": soft_skill_levels.get("analytical_level", 3),
                "teamwork": soft_skill_levels.get("communication_level", 3),
                "technical_interest": 3,
                "creativity": 3,
            }
            u_val = float(mapping.get(dim, 3)) / 5.0
        u_vals.append(np.clip(u_val, 0.0, 1.0))

    u_vec = np.array(u_vals, dtype=float)
    c_vec = np.array(c_vals, dtype=float)

    cos_sim = _safe_cosine(u_vec, c_vec)
    # Also reward closeness in magnitude (1 - mean absolute difference)
    mae = float(np.mean(np.abs(u_vec - c_vec)))
    closeness = float(np.clip(1.0 - mae, 0.0, 1.0))

    # Blend cosine alignment (50%) and trait closeness (50%)
    return float(np.clip(0.50 * cos_sim + 0.50 * closeness, 0.0, 1.0))


def _compute_preferences_batch(
    preferred_role: str,
    career_goals: str,
    expected_salary: int,
    preferred_env: str,
    careers_df: pd.DataFrame,
) -> np.ndarray:
    """
    Uses Scikit-learn TfidfVectorizer to measure semantic text similarity
    between student's role/goals and each career, blended with salary & env fit.
    """
    n = len(careers_df)
    if n == 0:
        return np.array([])

    user_text = f"{preferred_role or ''} {career_goals or ''}".strip()
    role_sims = np.full(n, 0.5, dtype=float)

    if user_text:
        corpus = [user_text] + [
            f"{row['title']} {row['category']} {row['short_description']}"
            for _, row in careers_df.iterrows()
        ]
        try:
            vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
            tfidf = vectorizer.fit_transform(corpus)
            sims = cosine_similarity(tfidf[0:1], tfidf[1:])[0]
            # Scale TF-IDF similarity nicely while keeping relative order
            max_sim = float(np.max(sims)) if np.max(sims) > 0 else 1.0
            role_sims = np.clip(0.25 + 0.75 * (sims / max_sim) * min(max_sim * 2.2, 1.0), 0.15, 1.0)
        except Exception:
            pass

    scores = []
    env_l = (preferred_env or "").lower().strip()

    for i, (_, row) in enumerate(careers_df.iterrows()):
        s_min = float(row.get("salary_min", 0))
        s_max = float(row.get("salary_max", 0))
        # Salary compatibility
        if expected_salary and expected_salary > 0 and s_max > 0:
            if s_min <= expected_salary <= s_max:
                sal_score = 1.0
            elif expected_salary < s_min:
                sal_score = 0.90  # career pays even more than expected
            else:
                gap = (expected_salary - s_max) / max(s_max, 1)
                sal_score = float(np.clip(1.0 - gap, 0.15, 0.9))
        else:
            sal_score = 0.65

        # Work environment compatibility
        envs = [e.lower() for e in (row.get("work_environments") or [])]
        if not env_l or env_l == "any":
            env_score = 0.8
        elif any(env_l in e or e in env_l for e in envs):
            env_score = 1.0
        else:
            env_score = 0.45

        combined = 0.55 * role_sims[i] + 0.25 * sal_score + 0.20 * env_score
        scores.append(float(np.clip(combined, 0.0, 1.0)))

    return np.array(scores, dtype=float)


def generate_career_recommendations(
    student_data: Dict[str, Any],
    careers_data: List[Dict[str, Any]],
    top_k: int = 5,
) -> List[Dict[str, Any]]:
    """
    Computes weighted match scores for all careers using Pandas, NumPy, and Scikit-learn,
    returns top_k ranked recommendations with full explainability breakdown.
    """
    if not careers_data:
        return []

    careers_df = pd.DataFrame(careers_data)

    user_skills: Dict[str, int] = student_data.get("skills", {})
    raw_langs = student_data.get("programming_languages") or ""
    user_prog_langs = [x.strip() for x in raw_langs.replace(";", ",").split(",") if x.strip()]
    user_interests: Dict[str, int] = student_data.get("interests", {})
    user_traits: Dict[str, float] = student_data.get("assessment_summary") or {}
    soft_levels = {
        "communication_level": student_data.get("communication_level", 3),
        "leadership_level": student_data.get("leadership_level", 3),
        "problem_solving_level": student_data.get("problem_solving_level", 3),
        "analytical_level": student_data.get("analytical_level", 3),
    }

    pref_scores = _compute_preferences_batch(
        preferred_role=student_data.get("preferred_job_role") or "",
        career_goals=student_data.get("career_goals") or "",
        expected_salary=student_data.get("expected_salary") or 0,
        preferred_env=student_data.get("preferred_work_environment") or "",
        careers_df=careers_df,
    )

    rows = []
    for idx, career in enumerate(careers_data):
        sk_score, matched, missing, to_improve = _compute_skills_score(
            user_skills=user_skills,
            user_prog_langs=user_prog_langs,
            career_skills=career.get("skills", []),
        )
        in_score = _compute_interests_score(
            user_interests=user_interests,
            career_interest_tags=career.get("interest_tags", []),
            career_category=career.get("category", ""),
        )
        ed_score = _compute_education_score(
            degree=student_data.get("degree") or "",
            department=student_data.get("department") or "",
            education_level=student_data.get("education_level") or "",
            cgpa=student_data.get("cgpa"),
            cgpa_scale=student_data.get("cgpa_scale") or "10.0",
            fav_subjects=student_data.get("favourite_subjects") or "",
            preferred_degrees=career.get("preferred_degrees", []),
            career_title=career.get("title", ""),
            career_category=career.get("category", ""),
        )
        as_score = _compute_assessment_score(
            user_traits=user_traits,
            soft_skill_levels=soft_levels,
            career_traits=career.get("trait_profile", {}),
        )
        pr_score = float(pref_scores[idx])

        raw_weighted = (
            WEIGHTS["skills"] * sk_score
            + WEIGHTS["interests"] * in_score
            + WEIGHTS["education"] * ed_score
            + WEIGHTS["assessment"] * as_score
            + WEIGHTS["preferences"] * pr_score
        )

        # Build concise human-readable explanation
        strengths = []
        if sk_score >= 0.65:
            strengths.append("strong skill alignment")
        elif matched:
            strengths.append(f"{len(matched)} matching skills")
        if in_score >= 0.65:
            strengths.append("aligned interests")
        if ed_score >= 0.75:
            strengths.append("relevant academic background")
        if as_score >= 0.72:
            strengths.append("strong personality & trait fit")
        if pr_score >= 0.72:
            strengths.append("matches career preferences")

        if strengths:
            explanation = (
                f"Recommended due to {', '.join(strengths[:3])}. "
                + (
                    f"Building {missing[0]['skill']} and {missing[1]['skill']} will significantly boost readiness."
                    if len(missing) >= 2
                    else (
                        f"Adding {missing[0]['skill']} will further strengthen your profile."
                        if len(missing) == 1
                        else "You already cover the core required skills for this role!"
                    )
                )
            )
        else:
            explanation = (
                f"Shows promising potential based on your profile. Focusing on "
                f"{missing[0]['skill'] if missing else 'core portfolio projects'} is your best next step."
            )

        rows.append({
            "career_id": career["id"],
            "title": career["title"],
            "raw_score": float(raw_weighted),
            "skills_score": round(sk_score * 100, 1),
            "interests_score": round(in_score * 100, 1),
            "education_score": round(ed_score * 100, 1),
            "assessment_score": round(as_score * 100, 1),
            "preferences_score": round(pr_score * 100, 1),
            "matched_skills": matched,
            "missing_skills": missing,
            "skills_to_improve": to_improve,
            "explanation": explanation,
        })

    # Convert to DataFrame for clean vectorized ranking & normalization
    res_df = pd.DataFrame(rows)
    res_df = res_df.sort_values(by="raw_score", ascending=False).reset_index(drop=True)

    # Honest normalized percentage scaling:
    # Keep true weighted score (raw * 100), never inflating weak profiles to 95%,
    # while ensuring scores stay strictly within [0, 99.5].
    res_df["match_score"] = (res_df["raw_score"] * 100.0).clip(lower=10.0, upper=99.0).round(1)

    top_results = res_df.head(top_k).to_dict(orient="records")
    for rank, item in enumerate(top_results, start=1):
        item["rank_position"] = rank
        item.pop("raw_score", None)

    return top_results


def compute_skill_gap_for_career(
    student_skills: Dict[str, int],
    user_prog_langs: List[str],
    career_skills: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Detailed skill gap breakdown for any chosen career."""
    sk_score, matched, missing, to_improve = _compute_skills_score(
        user_skills=student_skills,
        user_prog_langs=user_prog_langs,
        career_skills=career_skills,
    )
    existing_proficient = [s for s in matched if s["user_level"] >= s["required_level"]]
    return {
        "readiness_score": round(sk_score * 100, 1),
        "total_required": len(career_skills),
        "existing_skills": existing_proficient,
        "skills_to_improve": to_improve,
        "missing_skills": missing,
    }
