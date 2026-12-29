# CareerPath AI 🚀

**Tagline:** *Discover Your Potential. Build Your Future.*

CareerPath AI is a complete, full-stack **AI-Based Career Recommendation Platform** built for college students, graduates, and job seekers. It combines a modern React + Tailwind CSS SaaS interface, a FastAPI REST backend, normalized MySQL database schema, JWT authentication, and a real **Scikit-learn, Pandas & NumPy** weighted career matching engine.

---

## ✨ Key Features

- **Modern SaaS Landing Page:** Hero section, About CareerPath AI, How It Works, Popular Career Categories, Platform Features, Testimonials, FAQ Accordion, Contact Us form, and Responsive Footer.
- **Secure Authentication (JWT + bcrypt):** Register, Login, Logout, Forgot Password, Password Reset, Protected Routes, and Role-Based Access Control (Student / Admin).
- **Student Profile Module:** Personal info, academic details (degree, department, CGPA), technical & programming skills (with 1–5 proficiency sliders), soft skills, interests, and career preferences.
- **25-Question Interactive Career Assessment:** Evaluates logical thinking, creativity, technical interest, communication, leadership, problem-solving, analytical skills, teamwork, personality, and working preferences with Recharts trait visualizations.
- **ML Career Recommendation Engine:** Deterministic, explainable weighted matching across **16 careers**:
  - **Skills:** 35% (weighted proficiency coverage + cosine similarity)
  - **Interests:** 25% (vector cosine similarity + intensity-weighted overlap)
  - **Education:** 15% (degree family alignment + education level + normalized CGPA)
  - **Assessment Traits:** 15% (8-dimension trait cosine alignment & closeness)
  - **Career Preferences:** 10% (Scikit-learn TF-IDF role/goal similarity + salary & work environment fit)
- **Interactive Student Dashboard:** Personalized welcome, profile completion, assessment status, Top 5 AI matches, Recharts Skills bar chart, Interest distribution donut chart, Trait radar chart, Recommended Courses, Recently Viewed Careers, and Roadmap progress.
- **Explore Careers & Side-by-Side Comparison:** Search, category filters, skill filters, save to favourites, full career detail pages, and multi-career comparison table (up to 3 careers).
- **Skill Gap Analysis:** Side-by-side proficiency chart comparing your level vs. required level for any career, grouped into Existing, To Improve, and Missing skills with tailored courses.
- **Verified Course Recommendations:** 35+ curated courses with **real official URLs** (Harvard CS50, freeCodeCamp, Kaggle Learn, Coursera, Microsoft Learn, Google Skillshop, AWS Skill Builder, Figma Learn, Docker Docs, Kubernetes, MIT OCW, etc.).
- **Personalized 8-Step Career Roadmaps:** Interactive step-by-step checklists for all 16 careers with persistent DB progress tracking.
- **AI Career Advisor Chatbot:** Supports **Gemini (`GEMINI_API_KEY`)** or **OpenAI (`OPENAI_API_KEY`)** APIs via backend environment variables, with an intelligent profile-aware local advisory fallback when no API key is configured.
- **Admin Dashboard (RBAC):** Platform metrics, Recharts analytics (popular categories & top recommended careers), and management tabs for Users, Careers, Courses, and Assessment Questions.
- **Light & Dark Mode + Collapsible Sidebar:** Fully responsive across desktop, tablet, and mobile.

---

## 📁 Project Structure

```
careerpath-ai/
├── frontend/
│   ├── src/
│   │   ├── components/    (Logo, ProtectedRoute, LoadingSpinner, StatCard)
│   │   ├── context/       (AuthContext, ThemeContext)
│   │   ├── hooks/         (useToast)
│   │   ├── layouts/       (PublicLayout, DashboardLayout)
│   │   ├── pages/         (16 connected pages)
│   │   └── services/      (api.js)
│   ├── index.html
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.js
├── backend/
│   ├── app/
│   │   ├── config.py
│   │   ├── database/      (connection.py, seed_loader.py)
│   │   ├── middleware/    (auth.py - JWT & bcrypt)
│   │   ├── ml/            (recommender.py - Scikit-learn + Pandas + NumPy)
│   │   ├── models/        (models.py - SQLAlchemy ORM)
│   │   ├── routes/        (auth, student, assessment, recommendations, careers, courses, roadmap, chat, admin)
│   │   ├── schemas/       (schemas.py - Pydantic validation)
│   │   └── services/      (recommendation_service.py, chatbot_service.py)
│   ├── main.py
│   └── requirements.txt
├── database/
│   ├── schema.sql         (Normalized MySQL 8.0+ schema)
│   └── seed.sql           (16 careers, 66 skills, 10 interests, 25 MCQs, 35 courses, 128 roadmap steps)
├── .env.example
└── README.md
```

---

## 🔑 Demo Accounts (Auto-Seeded)

| Role    | Email                   | Password     |
|---------|-------------------------|--------------|
| Student | `student@careerpath.ai` | `Student@123`|
| Admin   | `admin@careerpath.ai`   | `Admin@123`  |

You can also click **Demo Student** or **Demo Admin** directly on the Login page!

---

## ⚙️ Installation & Setup

### 1. Configure Environment Variables

Copy `.env.example` to `.env` inside `careerpath-ai/`:

```bash
cp .env.example .env
```

#### Option A: Connect to MySQL (Recommended for Production)
1. Ensure MySQL 8.0+ is running locally.
2. Create tables and seed data using the provided SQL scripts:
   ```bash
   mysql -u root -p < database/schema.sql
   mysql -u root -p < database/seed.sql
   ```
3. Set in `.env`:
   ```env
   DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/careerpath_ai
   ```

#### Option B: Zero-Config Local Mode (SQLite Fallback)
If MySQL isn't installed on your machine yet, leave `DATABASE_URL` unset (or set `DATABASE_URL=sqlite:///./careerpath_ai.db`). FastAPI will automatically create all tables and seed the entire dataset on startup!

#### Optional: Live LLM API for Chatbot
Set either key in `.env`:
```env
GEMINI_API_KEY=your_gemini_api_key
# or
OPENAI_API_KEY=your_openai_api_key
```
If neither key is provided, the chatbot seamlessly uses its smart local advisory fallback informed by your profile and recommendations.

---

### 2. Run the Backend (FastAPI)

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

- API Base URL: `http://127.0.0.1:8000`
- Interactive Swagger Docs: `http://127.0.0.1:8000/docs`

---

### 3. Run the Frontend (React + Vite)

In a new terminal:

```bash
cd frontend
npm install
npm run dev
```

*(On Windows PowerShell if script execution policy blocks `npm`, use `npm.cmd install` and `npm.cmd run dev`.)*

- Frontend URL: `http://localhost:5173`

---

## 🔌 REST API Endpoints

| Module          | Endpoint                                  | Description                              |
|-----------------|-------------------------------------------|------------------------------------------|
| Auth            | `POST /api/auth/register`                 | Register new student account             |
| Auth            | `POST /api/auth/login`                    | Login & receive JWT                      |
| Auth            | `POST /api/auth/logout`                   | Logout                                   |
| Auth            | `GET /api/auth/me`                        | Current authenticated user               |
| Auth            | `POST /api/auth/forgot-password`          | Generate password reset token            |
| Auth            | `POST /api/auth/reset-password`           | Reset password with token                |
| Student         | `GET / PUT /api/student/profile`          | View / update profile, skills, interests |
| Student         | `GET /api/student/dashboard`              | Full student dashboard payload           |
| Student         | `GET /api/student/catalogs`               | Skills & interests catalogs              |
| Student         | `GET / POST /api/student/saved-careers`   | List / toggle bookmarked careers         |
| Assessment      | `GET /api/assessment/questions`           | Fetch 25 MCQ questions                   |
| Assessment      | `POST /api/assessment/submit`             | Save answers & compute trait profile     |
| Assessment      | `GET /api/assessment/results`             | Latest assessment results                |
| Recommendations | `POST /api/recommendations/generate`      | Run Scikit-learn ML engine               |
| Recommendations | `GET /api/recommendations`                | Get stored Top 5 career matches          |
| Recommendations | `GET /api/recommendations/skill-gap/{id}` | Detailed skill gap report                |
| Careers         | `GET /api/careers`                        | Search & filter career library           |
| Careers         | `GET /api/careers/{id}`                   | Career detail (+ tracks recently viewed) |
| Careers         | `GET /api/careers/compare?ids=1,2,3`      | Side-by-side career comparison           |
| Courses         | `GET /api/courses`                        | All verified courses with filters        |
| Courses         | `GET /api/courses/recommended`            | Courses matched to missing skills        |
| Roadmap         | `GET /api/roadmap?career_id={id}`         | Fetch 8-step roadmap & progress          |
| Roadmap         | `PUT /api/roadmap/progress`               | Toggle roadmap step completion           |
| Chatbot         | `GET / DELETE /api/chat/history`          | View / clear persisted chat history      |
| Chatbot         | `POST /api/chat`                          | Send message to AI career advisor        |
| Admin (RBAC)    | `GET /api/admin/dashboard`                | Platform metrics & chart data            |
| Admin (RBAC)    | `GET / PUT / DELETE /api/admin/users`     | User management                          |
| Admin (RBAC)    | `POST / DELETE /api/admin/careers`        | Career CRUD                              |
| Admin (RBAC)    | `POST / DELETE /api/admin/courses`        | Course CRUD                              |
| Admin (RBAC)    | `GET / POST / DELETE /api/admin/questions`| Assessment question CRUD                 |

---

## 🛡️ Security Notes

- Passwords hashed securely with **bcrypt** (12 rounds).
- Stateless **JWT** tokens with expiration verification.
- Input validation via **Pydantic v2**.
- Protected student & role-restricted admin routes.
- Parameterized ORM queries via **SQLAlchemy** preventing SQL injection.
- API keys stored strictly via `.env` environment variables (never exposed to the frontend).
- Configured CORS origins.

---

**CareerPath AI** — *Built as a complete, production-structured final-year project demonstration.*
