import logging
from typing import Dict, Any, Tuple
import httpx
from app.config import settings

logger = logging.getLogger("careerpath.chatbot")


async def _call_gemini(prompt: str, system_context: str) -> str:
    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-1.5-flash:generateContent?key={settings.GEMINI_API_KEY}"
    )
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": f"{system_context}\n\nStudent Question: {prompt}"}],
            }
        ],
        "generationConfig": {"temperature": 0.6, "maxOutputTokens": 700},
    }
    async with httpx.AsyncClient(timeout=20.0) as client:
        resp = await client.post(url, json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()


async def _call_openai(prompt: str, system_context: str) -> str:
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": system_context},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.6,
        "max_tokens": 700,
    }
    async with httpx.AsyncClient(timeout=20.0) as client:
        resp = await client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"].strip()


def _fallback_advisor(message: str, user_context: Dict[str, Any]) -> str:
    """
    Rich, personalized fallback advisor powered by the student's actual DB profile
    and recommendations when no external LLM API key is configured.
    """
    q = message.lower().strip()
    name = user_context.get("name", "there").split()[0]
    top_recs = user_context.get("top_careers", [])
    skills = user_context.get("skills", [])
    degree = user_context.get("degree") or "your current degree"

    top_career = top_recs[0]["title"] if top_recs else "Software Developer"
    top_score = top_recs[0]["match_score"] if top_recs else None
    missing_skills = top_recs[0].get("missing_skills", []) if top_recs else []
    missing_names = [m["skill"] for m in missing_skills[:4]] if missing_skills else ["SQL", "Python", "System Design"]

    if any(k in q for k in ["hi", "hello", "hey", "greet"]):
        rec_line = (
            f"Your top AI match right now is **{top_career}** ({top_score}% match)."
            if top_score
            else "Complete your profile and career assessment so I can personalize recommendations even further!"
        )
        return (
            f"Hello {name}! 👋 I'm your **CareerPath AI Advisor**.\n\n"
            f"{rec_line}\n\n"
            "You can ask me about:\n"
            "- Choosing the right career path\n"
            "- Closing your skill gaps & programming languages\n"
            "- Interview preparation & resume tips\n"
            "- Higher education & certifications\n"
            "- Courses and learning roadmaps"
        )

    if any(k in q for k in ["career", "recommend", "best fit", "which role", "choose"]):
        if top_recs:
            lines = "\n".join(
                f"{i+1}. **{r['title']}** — {r['match_score']}% match"
                for i, r in enumerate(top_recs[:5])
            )
            return (
                f"Based on your profile ({degree}) and AI analysis, here are your strongest career matches:\n\n"
                f"{lines}\n\n"
                f"**My advice:** Start exploring **{top_career}** first—check its **Skill Gap** page and follow the "
                "step-by-step **Career Roadmap** to build portfolio projects."
            )
        return (
            "To give you personalized career picks, visit **My Profile** to add your skills & interests, "
            "complete the **Career Assessment**, and click **Generate Recommendations**.\n\n"
            "In general, align your career choice across 3 pillars: **what you enjoy**, **what you're good at**, "
            "and **roles with strong market demand** (like AI Engineering, Cloud, Data Analytics, Cybersecurity, or UX Design)."
        )

    if any(k in q for k in ["skill", "gap", "learn", "programming", "language", "python", "java", "sql"]):
        skills_text = ", ".join(skills[:6]) if skills else "not yet added"
        missing_text = ", ".join(missing_names)
        return (
            f"Great question about skills, {name}!\n\n"
            f"- **Your listed skills:** {skills_text}\n"
            f"- **Priority skills to build next (for {top_career}):** {missing_text}\n\n"
            "**Recommended learning strategy:**\n"
            "1. Focus on **1–2 core languages/tools** at a time (e.g., Python + SQL for data/AI, JavaScript/TypeScript + React for web).\n"
            "2. Practice daily with mini-projects rather than only watching tutorials.\n"
            "3. Visit the **Courses** and **Skill Gap Analysis** pages for curated free & verified learning resources."
        )

    if any(k in q for k in ["interview", "prepare", "dsa", "leetcode", "coding test"]):
        return (
            f"Here is a practical **4-week interview prep plan** tailored toward **{top_career}**:\n\n"
            "1. **Week 1 — Fundamentals:** Review core domain concepts (OOP, DBMS, SQL, or UX/case frameworks depending on your role).\n"
            "2. **Week 2 — Problem Solving:** Solve 2–3 structured practice problems daily (focus on arrays, hash maps, strings, and basic graphs).\n"
            "3. **Week 3 — Projects & System Design:** Be ready to explain 2 strong projects using problem → approach → metrics → trade-offs.\n"
            "4. **Week 4 — Behavioral & Mock Interviews:** Practice the **STAR method** (Situation, Task, Action, Result) for teamwork and leadership questions."
        )

    if any(k in q for k in ["resume", "cv", "portfolio", "linkedin"]):
        return (
            "Here's how to build a standout student/graduate resume:\n\n"
            "- **Keep it 1 page** with clean formatting and clear section headers.\n"
            "- **Lead with impact:** Use action verbs + numbers (e.g., *\"Built a React/FastAPI app reducing manual lookup time by 40%\"*).\n"
            "- **Highlight 2–3 relevant projects** with live demos and GitHub links.\n"
            "- **Tailor keywords** to match job descriptions (check the required skills on CareerPath AI).\n"
            "- **Polish LinkedIn & GitHub:** Add a clear headline, pinned repos with READMEs, and your verified certificates."
        )

    if any(k in q for k in ["master", "higher education", "mba", "ms ", "m.tech", "phd", "degree"]):
        return (
            f"Thinking about higher education after {degree}? Consider these criteria:\n\n"
            "- **Specialized Tech Roles (AI/ML, Research, Data Science):** An MS in CS/Data Science/AI or strong research portfolio can accelerate entry.\n"
            "- **Management & Product:** Gain 1–3 years of industry experience before an MBA for the strongest ROI.\n"
            "- **Software/Web/Cloud/Cyber:** Practical projects, internships, and industry certifications (AWS, CompTIA, Azure) often outweigh a second degree early on.\n\n"
            "Would you like help comparing a job vs. higher studies for your specific target role?"
        )

    if any(k in q for k in ["course", "certificate", "certification", "resource"]):
        return (
            f"To level up for **{top_career}**, focus on courses that build **{', '.join(missing_names[:3])}**.\n\n"
            "Open the **Courses** section in your sidebar—CareerPath AI automatically ranks verified courses "
            "from Coursera, edX, freeCodeCamp, Kaggle, Microsoft Learn, Google, and AWS based on your missing skills."
        )

    if any(k in q for k in ["salary", "pay", "job", "opportunity", "market", "demand"]):
        return (
            f"Roles like **{top_career}**, AI/ML Engineer, Cloud Engineer, Cybersecurity Analyst, and Data Scientist "
            "continue to show strong demand across industries.\n\n"
            "To check exact salary ranges, growth outlooks, and required skills side-by-side, open **Explore Careers** "
            "and use the **Compare Careers** tool!"
        )

    return (
        f"I understand you're asking about: *\"{message}\"*\n\n"
        f"As your CareerPath AI Advisor, I'd recommend focusing on **{top_career}**"
        + (f" ({top_score}% match)" if top_score else "")
        + f" and strengthening skills like **{', '.join(missing_names[:3])}**.\n\n"
        "*(Note: Live LLM API key is not configured on this server, so I'm running in smart local advisory mode using your profile data. "
        "Set `GEMINI_API_KEY` or `OPENAI_API_KEY` in `.env` to enable full generative AI responses.)*"
    )


async def generate_chat_reply(message: str, user_context: Dict[str, Any]) -> Tuple[str, str]:
    """
    Returns (reply_text, provider_name).
    Tries Gemini or OpenAI when API keys are set, otherwise gracefully falls back.
    """
    top_recs = user_context.get("top_careers", [])
    rec_summary = ", ".join(f"{r['title']} ({r['match_score']}%)" for r in top_recs[:5]) or "None yet"
    skills_summary = ", ".join(user_context.get("skills", [])) or "Not provided"

    system_context = (
        "You are CareerPath AI, an expert, encouraging career guidance advisor for college students and job seekers. "
        f"Student name: {user_context.get('name', 'Student')}. "
        f"Degree/Department: {user_context.get('degree', 'N/A')} / {user_context.get('department', 'N/A')}. "
        f"Current skills: {skills_summary}. "
        f"Top AI-recommended careers: {rec_summary}. "
        "Give concise, practical, structured, encouraging advice about careers, skills, resumes, interviews, courses, and higher education. "
        "Never invent fake course URLs."
    )

    pref = settings.LLM_PROVIDER

    if pref in ("auto", "gemini") and settings.GEMINI_API_KEY:
        try:
            reply = await _call_gemini(message, system_context)
            return reply, "gemini-1.5-flash"
        except Exception as e:
            logger.warning("Gemini API call failed, falling back: %s", e)

    if pref in ("auto", "openai") and settings.OPENAI_API_KEY:
        try:
            reply = await _call_openai(message, system_context)
            return reply, "gpt-4o-mini"
        except Exception as e:
            logger.warning("OpenAI API call failed, falling back: %s", e)

    return _fallback_advisor(message, user_context), "local-advisor"
