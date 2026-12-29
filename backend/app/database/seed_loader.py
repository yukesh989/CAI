"""
CareerPath AI - Comprehensive Seed Data Loader
Populates skills, interests, 16 careers, 25 assessment questions, 30+ verified courses,
8-step personalized roadmaps for every career, and demo admin/student accounts.
Idempotent: safe to run on every startup.
"""
import logging
from sqlalchemy.orm import Session
from app.models.models import (
    User, StudentProfile, Skill, StudentSkill, Interest, StudentInterest,
    AssessmentQuestion, AssessmentAnswer, Career, CareerSkill,
    Course, CareerCourse, Roadmap
)
from app.middleware.auth import hash_password

logger = logging.getLogger("careerpath.seed")

SKILLS_DATA = [
    # Programming
    ("Python", "programming"),
    ("JavaScript", "programming"),
    ("TypeScript", "programming"),
    ("Java", "programming"),
    ("C++", "programming"),
    ("SQL", "programming"),
    ("R", "programming"),
    ("HTML/CSS", "programming"),
    # Technical & Frameworks
    ("React", "technical"),
    ("Node.js", "technical"),
    ("REST APIs", "technical"),
    ("Data Structures & Algorithms", "technical"),
    ("Machine Learning", "technical"),
    ("Deep Learning", "technical"),
    ("NLP", "technical"),
    ("Statistics", "technical"),
    ("Data Visualization", "technical"),
    ("Excel", "tool"),
    ("Power BI", "tool"),
    ("Tableau", "tool"),
    ("Git", "tool"),
    ("Docker", "tool"),
    ("Kubernetes", "tool"),
    ("AWS", "technical"),
    ("Azure", "technical"),
    ("Linux", "technical"),
    ("Networking", "technical"),
    ("Cybersecurity", "technical"),
    ("SIEM & Threat Analysis", "technical"),
    ("Penetration Testing", "technical"),
    ("Database Design", "technical"),
    ("MySQL", "tool"),
    ("PostgreSQL", "tool"),
    ("MongoDB", "tool"),
    ("CI/CD", "technical"),
    ("Terraform", "tool"),
    ("Pandas & NumPy", "technical"),
    ("Scikit-learn", "technical"),
    ("PyTorch / TensorFlow", "technical"),
    ("System Design", "technical"),
    # Design & Marketing
    ("Figma", "tool"),
    ("UI Design", "domain"),
    ("UX Research", "domain"),
    ("Wireframing & Prototyping", "domain"),
    ("Adobe Photoshop", "tool"),
    ("Adobe Illustrator", "tool"),
    ("Typography & Color Theory", "domain"),
    ("Branding", "domain"),
    ("SEO", "domain"),
    ("Social Media Marketing", "domain"),
    ("Content Strategy", "domain"),
    ("Google Analytics", "tool"),
    # Business, Teaching & Soft Skills
    ("Business Analysis", "domain"),
    ("Agile & Scrum", "domain"),
    ("Project Management", "domain"),
    ("Stakeholder Management", "domain"),
    ("Curriculum Design", "domain"),
    ("Classroom Management", "domain"),
    ("Public Speaking", "soft"),
    ("Communication", "soft"),
    ("Leadership", "soft"),
    ("Problem Solving", "soft"),
    ("Analytical Thinking", "soft"),
    ("Teamwork", "soft"),
    ("Creativity", "soft"),
    ("Time Management", "soft"),
]

INTERESTS_DATA = [
    ("Technology", "Building software, systems, and modern digital products"),
    ("Data & AI", "Working with data, machine learning, analytics, and intelligent systems"),
    ("Design", "Visual design, user experience, creativity, and digital media"),
    ("Business", "Strategy, operations, entrepreneurship, and market growth"),
    ("Security", "Protecting systems, networks, and sensitive digital assets"),
    ("Science", "Empirical inquiry, mathematics, experimentation, and discovery"),
    ("Research", "Deep investigation, publishing, and advancing knowledge"),
    ("Teaching", "Mentoring, educating, and empowering learners"),
    ("Management", "Leading teams, planning projects, and delivering results"),
    ("Marketing", "Storytelling, audience growth, branding, and digital campaigns"),
]

CAREERS_DATA = [
    {
        "title": "Software Developer",
        "slug": "software-developer",
        "category": "Software & Engineering",
        "short_description": "Design, build, test, and maintain reliable software applications across platforms.",
        "description": "Software Developers engineer the applications, APIs, and distributed systems that power businesses and everyday life. They collaborate with product managers, designers, and QA teams to translate requirements into scalable, maintainable code.",
        "education_requirements": "Bachelor's in Computer Science, Software Engineering, IT, or equivalent portfolio",
        "preferred_degrees": ["Computer Science", "Software Engineering", "Information Technology", "B.Tech", "BCA", "MCA"],
        "salary_min": 75000,
        "salary_max": 145000,
        "growth_outlook": "Very High (+17%)",
        "growth_description": "Strong sustained global demand across SaaS, fintech, healthcare, AI startups, and enterprise engineering.",
        "responsibilities": [
            "Write clean, modular, well-tested application code",
            "Design REST APIs, database schemas, and software architecture",
            "Participate in code reviews, debugging, and performance tuning",
            "Collaborate in Agile sprints with cross-functional teams",
        ],
        "interest_tags": ["Technology", "Science"],
        "trait_profile": {"logical_thinking": 0.9, "creativity": 0.65, "technical_interest": 0.95, "communication": 0.65, "leadership": 0.55, "problem_solving": 0.95, "analytical_skills": 0.85, "teamwork": 0.75},
        "work_environments": ["Remote", "Hybrid", "On-site"],
        "demand_score": 95,
        "skills": [
            ("Python", 0.85, 3, True), ("JavaScript", 0.8, 3, True), ("Java", 0.7, 3, False),
            ("Data Structures & Algorithms", 0.95, 4, True), ("SQL", 0.8, 3, True),
            ("Git", 0.9, 3, True), ("REST APIs", 0.85, 3, True),
            ("System Design", 0.7, 3, False), ("Problem Solving", 0.9, 4, True), ("Teamwork", 0.75, 3, False),
        ],
    },
    {
        "title": "Data Scientist",
        "slug": "data-scientist",
        "category": "Data & AI",
        "short_description": "Extract predictive insights from complex datasets using statistics and machine learning.",
        "description": "Data Scientists combine statistical modeling, machine learning, programming, and business intuition to uncover patterns in large datasets, build predictive models, and guide strategic decision-making.",
        "education_requirements": "Bachelor's or Master's in Data Science, CS, Statistics, Mathematics, or related STEM field",
        "preferred_degrees": ["Data Science", "Statistics", "Mathematics", "Computer Science", "AI", "M.Sc", "B.Tech"],
        "salary_min": 95000,
        "salary_max": 165000,
        "growth_outlook": "Explosive (+36%)",
        "growth_description": "One of the fastest-growing technical careers globally due to enterprise AI adoption and data-driven products.",
        "responsibilities": [
            "Clean, explore, and engineer features from large structured/unstructured datasets",
            "Train, evaluate, and validate machine learning and statistical models",
            "Communicate actionable findings through visualizations and executive summaries",
            "Run A/B tests and design experimentation frameworks",
        ],
        "interest_tags": ["Data & AI", "Science", "Research", "Technology"],
        "trait_profile": {"logical_thinking": 0.95, "creativity": 0.65, "technical_interest": 0.9, "communication": 0.75, "leadership": 0.55, "problem_solving": 0.95, "analytical_skills": 0.98, "teamwork": 0.7},
        "work_environments": ["Remote", "Hybrid", "On-site"],
        "demand_score": 96,
        "skills": [
            ("Python", 0.95, 4, True), ("Statistics", 0.95, 4, True), ("Machine Learning", 0.95, 4, True),
            ("Pandas & NumPy", 0.9, 4, True), ("Scikit-learn", 0.85, 3, True), ("SQL", 0.9, 4, True),
            ("Data Visualization", 0.8, 3, True), ("Analytical Thinking", 0.95, 4, True),
            ("Communication", 0.75, 3, False), ("R", 0.45, 2, False),
        ],
    },
    {
        "title": "Data Analyst",
        "slug": "data-analyst",
        "category": "Data & AI",
        "short_description": "Transform raw business data into dashboards, reports, and clear strategic insights.",
        "description": "Data Analysts collect, process, and analyze structured datasets to answer key business questions. They build interactive dashboards using Excel, SQL, Power BI, and Tableau to help organizations make informed decisions.",
        "education_requirements": "Bachelor's in Data Analytics, Computer Science, Statistics, Economics, Business, or related field",
        "preferred_degrees": ["Data Analytics", "Statistics", "Computer Science", "Business", "Economics", "BBA", "B.Sc", "B.Tech"],
        "salary_min": 60000,
        "salary_max": 105000,
        "growth_outlook": "Very High (+23%)",
        "growth_description": "Strong entry-to-senior career ladder across finance, e-commerce, healthcare, consulting, and SaaS.",
        "responsibilities": [
            "Query databases with SQL and clean data using Python or Excel",
            "Create automated KPI dashboards in Power BI or Tableau",
            "Identify trends, anomalies, and business growth opportunities",
            "Present data stories clearly to non-technical stakeholders",
        ],
        "interest_tags": ["Data & AI", "Business", "Technology"],
        "trait_profile": {"logical_thinking": 0.85, "creativity": 0.55, "technical_interest": 0.75, "communication": 0.8, "leadership": 0.5, "problem_solving": 0.85, "analytical_skills": 0.95, "teamwork": 0.75},
        "work_environments": ["Remote", "Hybrid", "On-site"],
        "demand_score": 92,
        "skills": [
            ("Excel", 0.95, 4, True), ("SQL", 0.95, 4, True), ("Python", 0.75, 3, True),
            ("Power BI", 0.85, 3, True), ("Tableau", 0.75, 3, False),
            ("Data Visualization", 0.9, 4, True), ("Statistics", 0.8, 3, True),
            ("Analytical Thinking", 0.95, 4, True), ("Communication", 0.8, 3, True),
        ],
    },
    {
        "title": "AI Engineer",
        "slug": "ai-engineer",
        "category": "Data & AI",
        "short_description": "Build and deploy production AI systems, LLM applications, and intelligent agents.",
        "description": "AI Engineers bridge artificial intelligence research and production software engineering. They integrate large language models, neural networks, RAG pipelines, and inference APIs into reliable, scalable user-facing products.",
        "education_requirements": "Bachelor's or Master's in CS, AI, Data Science, Electrical Engineering, or strong ML/AI portfolio",
        "preferred_degrees": ["Artificial Intelligence", "Computer Science", "Data Science", "B.Tech", "M.Tech", "M.Sc"],
        "salary_min": 110000,
        "salary_max": 190000,
        "growth_outlook": "Explosive (+38%)",
        "growth_description": "Massive industry investment in generative AI, autonomous workflows, and enterprise copilots.",
        "responsibilities": [
            "Design and deploy LLM-powered applications and API services",
            "Build deep learning, NLP, and vector retrieval pipelines",
            "Optimize model latency, accuracy, safety, and inference costs",
            "Collaborate with software and MLOps teams for reliable production rollouts",
        ],
        "interest_tags": ["Data & AI", "Technology", "Research", "Science"],
        "trait_profile": {"logical_thinking": 0.95, "creativity": 0.78, "technical_interest": 0.98, "communication": 0.65, "leadership": 0.55, "problem_solving": 0.95, "analytical_skills": 0.95, "teamwork": 0.72},
        "work_environments": ["Remote", "Hybrid"],
        "demand_score": 98,
        "skills": [
            ("Python", 0.95, 4, True), ("Machine Learning", 0.9, 4, True), ("Deep Learning", 0.9, 4, True),
            ("NLP", 0.85, 3, True), ("PyTorch / TensorFlow", 0.85, 3, True), ("REST APIs", 0.8, 3, True),
            ("Docker", 0.75, 3, False), ("Git", 0.8, 3, True), ("Data Structures & Algorithms", 0.8, 3, True),
            ("Problem Solving", 0.9, 4, True),
        ],
    },
    {
        "title": "Machine Learning Engineer",
        "slug": "machine-learning-engineer",
        "category": "Data & AI",
        "short_description": "Productionize, scale, monitor, and optimize machine learning pipelines and models.",
        "description": "Machine Learning Engineers take experimental models and transform them into reliable, low-latency, self-monitoring production systems capable of serving millions of predictions in real time.",
        "education_requirements": "Bachelor's or Master's in CS, ML, Data Science, Math, or equivalent engineering background",
        "preferred_degrees": ["Machine Learning", "Computer Science", "Data Science", "Mathematics", "B.Tech", "M.Tech"],
        "salary_min": 105000,
        "salary_max": 180000,
        "growth_outlook": "Explosive (+32%)",
        "growth_description": "Critical role for companies deploying personalization, fraud detection, vision, and recommendation systems.",
        "responsibilities": [
            "Build automated data ingestion, training, and evaluation pipelines",
            "Containerize and serve ML models with Docker, Kubernetes, and cloud platforms",
            "Monitor model drift, data quality, and latency SLAs",
            "Implement feature stores and scalable inference APIs",
        ],
        "interest_tags": ["Data & AI", "Technology", "Science"],
        "trait_profile": {"logical_thinking": 0.95, "creativity": 0.6, "technical_interest": 0.96, "communication": 0.62, "leadership": 0.5, "problem_solving": 0.95, "analytical_skills": 0.95, "teamwork": 0.72},
        "work_environments": ["Remote", "Hybrid"],
        "demand_score": 94,
        "skills": [
            ("Python", 0.95, 4, True), ("Machine Learning", 0.95, 4, True), ("Scikit-learn", 0.9, 4, True),
            ("PyTorch / TensorFlow", 0.85, 3, True), ("Pandas & NumPy", 0.9, 4, True),
            ("Docker", 0.8, 3, True), ("SQL", 0.75, 3, True), ("AWS", 0.7, 3, False),
            ("CI/CD", 0.7, 3, False), ("Statistics", 0.85, 3, True),
        ],
    },
    {
        "title": "Cybersecurity Analyst",
        "slug": "cybersecurity-analyst",
        "category": "Security & Infrastructure",
        "short_description": "Protect organizations from cyber threats, breaches, and vulnerabilities.",
        "description": "Cybersecurity Analysts monitor networks and systems for suspicious activity, investigate security incidents, run vulnerability assessments, and strengthen defensive posture against modern cyberattacks.",
        "education_requirements": "Bachelor's in Cybersecurity, CS, IT, Networking, or security certifications (Security+, CEH)",
        "preferred_degrees": ["Cybersecurity", "Computer Science", "Information Technology", "Networking", "B.Tech", "BCA"],
        "salary_min": 78000,
        "salary_max": 140000,
        "growth_outlook": "Very High (+33%)",
        "growth_description": "Persistent global talent shortage ensures strong job security and rapid salary growth.",
        "responsibilities": [
            "Monitor SIEM dashboards and respond to security alerts",
            "Conduct vulnerability scans and basic penetration testing",
            "Document incident response playbooks and compliance audits",
            "Educate employees on phishing and security best practices",
        ],
        "interest_tags": ["Security", "Technology", "Research"],
        "trait_profile": {"logical_thinking": 0.9, "creativity": 0.6, "technical_interest": 0.92, "communication": 0.7, "leadership": 0.55, "problem_solving": 0.94, "analytical_skills": 0.92, "teamwork": 0.7},
        "work_environments": ["Hybrid", "On-site", "Remote"],
        "demand_score": 94,
        "skills": [
            ("Cybersecurity", 0.95, 4, True), ("Networking", 0.9, 4, True), ("Linux", 0.85, 3, True),
            ("SIEM & Threat Analysis", 0.85, 3, True), ("Penetration Testing", 0.75, 3, False),
            ("Python", 0.65, 2, False), ("Problem Solving", 0.9, 4, True), ("Analytical Thinking", 0.9, 4, True),
        ],
    },
    {
        "title": "Web Developer",
        "slug": "web-developer",
        "category": "Software & Engineering",
        "short_description": "Create fast, responsive, accessible websites and modern full-stack web apps.",
        "description": "Web Developers build the interfaces and server logic behind modern websites, SaaS dashboards, and e-commerce platforms using HTML, CSS, JavaScript, React, Node.js, and cloud databases.",
        "education_requirements": "Bachelor's in CS/IT or strong full-stack portfolio of deployed web applications",
        "preferred_degrees": ["Computer Science", "Information Technology", "Software Engineering", "BCA", "B.Tech", "MCA"],
        "salary_min": 62000,
        "salary_max": 125000,
        "growth_outlook": "High (+16%)",
        "growth_description": "Continuous demand for modern responsive web apps, PWAs, and SaaS frontends.",
        "responsibilities": [
            "Develop responsive UI components with React, HTML, CSS, and JavaScript",
            "Build and integrate REST APIs with backend services and databases",
            "Optimize web performance, accessibility, and cross-browser compatibility",
            "Deploy, test, and maintain live web applications",
        ],
        "interest_tags": ["Technology", "Design"],
        "trait_profile": {"logical_thinking": 0.82, "creativity": 0.82, "technical_interest": 0.9, "communication": 0.7, "leadership": 0.45, "problem_solving": 0.85, "analytical_skills": 0.75, "teamwork": 0.75},
        "work_environments": ["Remote", "Hybrid", "Freelance"],
        "demand_score": 91,
        "skills": [
            ("HTML/CSS", 0.95, 4, True), ("JavaScript", 0.95, 4, True), ("React", 0.9, 4, True),
            ("TypeScript", 0.75, 3, False), ("Node.js", 0.75, 3, False), ("REST APIs", 0.85, 3, True),
            ("Git", 0.85, 3, True), ("SQL", 0.65, 2, False), ("Creativity", 0.7, 3, False),
        ],
    },
    {
        "title": "UI/UX Designer",
        "slug": "ui-ux-designer",
        "category": "Design & Creative",
        "short_description": "Craft intuitive, human-centered digital interfaces and seamless user journeys.",
        "description": "UI/UX Designers combine user research, psychology, wireframing, prototyping, and visual craft to ensure digital products are effortless, accessible, and delightful to use.",
        "education_requirements": "Bachelor's in Design, HCI, Multimedia, CS, or strong UX case-study portfolio",
        "preferred_degrees": ["Design", "B.Des", "HCI", "Visual Arts", "Multimedia", "Computer Science"],
        "salary_min": 65000,
        "salary_max": 130000,
        "growth_outlook": "High (+16%)",
        "growth_description": "Every product-led software company relies on UX designers to improve conversion and retention.",
        "responsibilities": [
            "Conduct user interviews, usability testing, and journey mapping",
            "Create wireframes, interactive prototypes, and high-fidelity mockups in Figma",
            "Build and maintain scalable design systems and component libraries",
            "Partner closely with engineers to ensure pixel-accurate implementation",
        ],
        "interest_tags": ["Design", "Technology", "Research"],
        "trait_profile": {"logical_thinking": 0.7, "creativity": 0.96, "technical_interest": 0.65, "communication": 0.88, "leadership": 0.55, "problem_solving": 0.85, "analytical_skills": 0.72, "teamwork": 0.88},
        "work_environments": ["Remote", "Hybrid", "Freelance"],
        "demand_score": 88,
        "skills": [
            ("Figma", 0.95, 4, True), ("UI Design", 0.95, 4, True), ("UX Research", 0.9, 4, True),
            ("Wireframing & Prototyping", 0.9, 4, True), ("Typography & Color Theory", 0.8, 3, True),
            ("Creativity", 0.95, 4, True), ("Communication", 0.85, 4, True), ("HTML/CSS", 0.45, 2, False),
        ],
    },
    {
        "title": "Cloud Engineer",
        "slug": "cloud-engineer",
        "category": "Security & Infrastructure",
        "short_description": "Architect, automate, and manage scalable cloud infrastructure on AWS, Azure, or GCP.",
        "description": "Cloud Engineers design resilient cloud environments, automate infrastructure as code, configure CI/CD pipelines, and optimize security, reliability, and cost across modern cloud platforms.",
        "education_requirements": "Bachelor's in CS, IT, Networking, or cloud certifications (AWS SAA, Azure AZ-104)",
        "preferred_degrees": ["Computer Science", "Information Technology", "Networking", "Cloud Computing", "B.Tech"],
        "salary_min": 92000,
        "salary_max": 160000,
        "growth_outlook": "Very High (+26%)",
        "growth_description": "Enterprise cloud migration and multi-cloud architectures fuel continuous demand.",
        "responsibilities": [
            "Provision and manage cloud services using Terraform and automation scripts",
            "Containerize workloads with Docker and orchestrate via Kubernetes",
            "Implement CI/CD pipelines, monitoring, and disaster recovery",
            "Optimize cloud spend, IAM security, and high-availability networking",
        ],
        "interest_tags": ["Technology", "Security"],
        "trait_profile": {"logical_thinking": 0.9, "creativity": 0.55, "technical_interest": 0.95, "communication": 0.65, "leadership": 0.55, "problem_solving": 0.92, "analytical_skills": 0.86, "teamwork": 0.78},
        "work_environments": ["Remote", "Hybrid"],
        "demand_score": 93,
        "skills": [
            ("AWS", 0.9, 4, True), ("Azure", 0.7, 3, False), ("Linux", 0.9, 4, True),
            ("Docker", 0.9, 4, True), ("Kubernetes", 0.8, 3, True), ("CI/CD", 0.85, 3, True),
            ("Terraform", 0.8, 3, True), ("Networking", 0.8, 3, True), ("Python", 0.65, 2, False),
        ],
    },
    {
        "title": "Business Analyst",
        "slug": "business-analyst",
        "category": "Business & Management",
        "short_description": "Bridge business objectives and technology solutions through data and requirements analysis.",
        "description": "Business Analysts analyze organizational workflows, elicit stakeholder requirements, evaluate metrics, and recommend practical process or software improvements that drive measurable business value.",
        "education_requirements": "Bachelor's in Business, Management, Economics, IT, Computer Science, or MBA",
        "preferred_degrees": ["Business", "BBA", "MBA", "Economics", "Commerce", "Information Technology", "Computer Science"],
        "salary_min": 65000,
        "salary_max": 120000,
        "growth_outlook": "High (+14%)",
        "growth_description": "Vital connector role across consulting, banking, healthcare, retail, and IT enterprises.",
        "responsibilities": [
            "Gather, document, and prioritize stakeholder business requirements",
            "Analyze KPIs, financial data, and process bottlenecks using Excel and SQL",
            "Translate business needs into clear user stories and wireframes",
            "Track project impact and communicate updates to leadership",
        ],
        "interest_tags": ["Business", "Management", "Data & AI"],
        "trait_profile": {"logical_thinking": 0.82, "creativity": 0.6, "technical_interest": 0.62, "communication": 0.95, "leadership": 0.78, "problem_solving": 0.88, "analytical_skills": 0.9, "teamwork": 0.9},
        "work_environments": ["Hybrid", "On-site", "Remote"],
        "demand_score": 87,
        "skills": [
            ("Business Analysis", 0.95, 4, True), ("Excel", 0.9, 4, True), ("SQL", 0.8, 3, True),
            ("Power BI", 0.7, 3, False), ("Stakeholder Management", 0.9, 4, True),
            ("Communication", 0.95, 4, True), ("Analytical Thinking", 0.9, 4, True),
            ("Agile & Scrum", 0.75, 3, False), ("Problem Solving", 0.85, 4, True),
        ],
    },
    {
        "title": "Digital Marketing Specialist",
        "slug": "digital-marketing-specialist",
        "category": "Marketing & Media",
        "short_description": "Grow brands online through SEO, content strategy, social media, and analytics.",
        "description": "Digital Marketing Specialists plan and execute multi-channel campaigns across search, social, email, and paid media, analyzing conversion data to maximize brand awareness and customer acquisition.",
        "education_requirements": "Bachelor's in Marketing, Business, Communications, Media, or proven campaign portfolio",
        "preferred_degrees": ["Marketing", "Business", "BBA", "Communications", "Media", "MBA", "Commerce"],
        "salary_min": 50000,
        "salary_max": 98000,
        "growth_outlook": "High (+10%)",
        "growth_description": "Every digital-first brand competes for online reach, performance marketing, and SEO talent.",
        "responsibilities": [
            "Plan and execute SEO, social media, email, and paid ad campaigns",
            "Track traffic, engagement, and ROI with Google Analytics",
            "Produce engaging copy, landing pages, and content calendars",
            "A/B test creatives and optimize customer acquisition funnels",
        ],
        "interest_tags": ["Marketing", "Business", "Design"],
        "trait_profile": {"logical_thinking": 0.65, "creativity": 0.9, "technical_interest": 0.55, "communication": 0.95, "leadership": 0.65, "problem_solving": 0.75, "analytical_skills": 0.75, "teamwork": 0.85},
        "work_environments": ["Remote", "Hybrid", "Freelance"],
        "demand_score": 84,
        "skills": [
            ("SEO", 0.95, 4, True), ("Social Media Marketing", 0.9, 4, True),
            ("Content Strategy", 0.9, 4, True), ("Google Analytics", 0.85, 3, True),
            ("Branding", 0.75, 3, False), ("Communication", 0.9, 4, True),
            ("Creativity", 0.9, 4, True), ("Analytical Thinking", 0.7, 3, False),
        ],
    },
    {
        "title": "Graphic Designer",
        "slug": "graphic-designer",
        "category": "Design & Creative",
        "short_description": "Create compelling visual identities, brand graphics, illustrations, and layouts.",
        "description": "Graphic Designers communicate ideas visually through typography, color, imagery, and layout across digital campaigns, brand systems, packaging, presentations, and print media.",
        "education_requirements": "Bachelor's in Graphic Design, Fine Arts, Visual Communication, or strong design portfolio",
        "preferred_degrees": ["Graphic Design", "Fine Arts", "Visual Communication", "B.Des", "Animation", "Multimedia"],
        "salary_min": 46000,
        "salary_max": 90000,
        "growth_outlook": "Moderate (+4%)",
        "growth_description": "Strong digital brand, social media, and motion design opportunities especially with UI/Figma skills.",
        "responsibilities": [
            "Design brand logos, visual guidelines, posters, and digital assets",
            "Produce social media creatives, pitch decks, and marketing visuals",
            "Collaborate with marketing and product teams on creative direction",
            "Maintain consistent typography, color, and brand polish across media",
        ],
        "interest_tags": ["Design", "Marketing"],
        "trait_profile": {"logical_thinking": 0.5, "creativity": 0.98, "technical_interest": 0.45, "communication": 0.78, "leadership": 0.45, "problem_solving": 0.72, "analytical_skills": 0.52, "teamwork": 0.75},
        "work_environments": ["Remote", "Hybrid", "Freelance", "On-site"],
        "demand_score": 76,
        "skills": [
            ("Adobe Photoshop", 0.9, 4, True), ("Adobe Illustrator", 0.9, 4, True),
            ("Typography & Color Theory", 0.95, 4, True), ("Branding", 0.85, 3, True),
            ("Figma", 0.7, 3, False), ("Creativity", 0.98, 5, True),
            ("Communication", 0.75, 3, False), ("Time Management", 0.75, 3, False),
        ],
    },
    {
        "title": "Database Administrator",
        "slug": "database-administrator",
        "category": "Security & Infrastructure",
        "short_description": "Ensure databases are fast, secure, reliable, backed up, and well-structured.",
        "description": "Database Administrators (DBAs) design, secure, tune, and maintain mission-critical relational and NoSQL databases so applications stay fast, accurate, and resilient around the clock.",
        "education_requirements": "Bachelor's in CS, IT, Information Systems, or database certifications",
        "preferred_degrees": ["Computer Science", "Information Technology", "Information Systems", "BCA", "MCA", "B.Tech"],
        "salary_min": 75000,
        "salary_max": 135000,
        "growth_outlook": "Steady (+9%)",
        "growth_description": "Essential backbone role across banking, healthcare, telecom, SaaS, and government systems.",
        "responsibilities": [
            "Design normalized database schemas, indexes, and access controls",
            "Tune slow queries, manage replication, and automate backups",
            "Monitor database uptime, storage growth, and security compliance",
            "Plan and execute zero-downtime migrations and upgrades",
        ],
        "interest_tags": ["Technology", "Data & AI", "Security"],
        "trait_profile": {"logical_thinking": 0.92, "creativity": 0.4, "technical_interest": 0.9, "communication": 0.6, "leadership": 0.5, "problem_solving": 0.92, "analytical_skills": 0.92, "teamwork": 0.68},
        "work_environments": ["Hybrid", "On-site", "Remote"],
        "demand_score": 82,
        "skills": [
            ("SQL", 0.98, 5, True), ("Database Design", 0.95, 4, True),
            ("MySQL", 0.85, 4, True), ("PostgreSQL", 0.8, 3, False),
            ("MongoDB", 0.65, 2, False), ("Linux", 0.75, 3, True),
            ("Cybersecurity", 0.7, 3, False), ("Analytical Thinking", 0.9, 4, True),
        ],
    },
    {
        "title": "Network Engineer",
        "slug": "network-engineer",
        "category": "Security & Infrastructure",
        "short_description": "Design, configure, and troubleshoot enterprise LAN, WAN, and cloud networks.",
        "description": "Network Engineers plan, implement, and optimize the wired, wireless, and cloud networking infrastructure that keeps organizations connected securely and with minimal downtime.",
        "education_requirements": "Bachelor's in Networking, IT, Electronics, CS, or Cisco CCNA/CCNP certifications",
        "preferred_degrees": ["Networking", "Computer Science", "Information Technology", "Electronics", "ECE", "B.Tech"],
        "salary_min": 72000,
        "salary_max": 128000,
        "growth_outlook": "Steady (+6%)",
        "growth_description": "Stable enterprise demand boosted by cloud hybrid connectivity and zero-trust security.",
        "responsibilities": [
            "Configure routers, switches, firewalls, VPNs, and wireless infrastructure",
            "Monitor network latency, bandwidth, and fault recovery",
            "Troubleshoot connectivity incidents and apply firmware updates",
            "Document network topologies and enforce segmentation policies",
        ],
        "interest_tags": ["Technology", "Security"],
        "trait_profile": {"logical_thinking": 0.88, "creativity": 0.4, "technical_interest": 0.9, "communication": 0.62, "leadership": 0.5, "problem_solving": 0.92, "analytical_skills": 0.84, "teamwork": 0.7},
        "work_environments": ["On-site", "Hybrid"],
        "demand_score": 80,
        "skills": [
            ("Networking", 0.98, 5, True), ("Linux", 0.8, 3, True),
            ("Cybersecurity", 0.8, 3, True), ("AWS", 0.6, 2, False),
            ("Problem Solving", 0.9, 4, True), ("Analytical Thinking", 0.8, 3, True),
            ("Teamwork", 0.7, 3, False),
        ],
    },
    {
        "title": "Teacher",
        "slug": "teacher",
        "category": "Education & Training",
        "short_description": "Educate, inspire, and guide students through structured lessons and mentorship.",
        "description": "Teachers and Educators design engaging curricula, deliver clear instruction, adapt to diverse learning styles, and foster curiosity, confidence, and critical thinking in classrooms or online academies.",
        "education_requirements": "Bachelor's in Education (B.Ed) or subject area + teaching credential / M.Ed",
        "preferred_degrees": ["Education", "B.Ed", "M.Ed", "Arts", "Science", "Literature", "Mathematics", "Psychology"],
        "salary_min": 42000,
        "salary_max": 85000,
        "growth_outlook": "Stable (+5%)",
        "growth_description": "Consistent lifelong demand across schools, colleges, edtech, and corporate technical training.",
        "responsibilities": [
            "Design lesson plans, assignments, and interactive assessments",
            "Teach concepts clearly across diverse student learning paces",
            "Mentor students and communicate progress with families/administrators",
            "Integrate modern edtech tools to make learning engaging",
        ],
        "interest_tags": ["Teaching", "Research", "Science"],
        "trait_profile": {"logical_thinking": 0.68, "creativity": 0.82, "technical_interest": 0.45, "communication": 0.98, "leadership": 0.86, "problem_solving": 0.78, "analytical_skills": 0.68, "teamwork": 0.9},
        "work_environments": ["On-site", "Hybrid", "Remote"],
        "demand_score": 78,
        "skills": [
            ("Curriculum Design", 0.95, 4, True), ("Classroom Management", 0.9, 4, True),
            ("Public Speaking", 0.95, 4, True), ("Communication", 0.98, 5, True),
            ("Leadership", 0.85, 4, True), ("Creativity", 0.8, 3, False),
            ("Time Management", 0.85, 3, True), ("Teamwork", 0.8, 3, False),
        ],
    },
    {
        "title": "Project Manager",
        "slug": "project-manager",
        "category": "Business & Management",
        "short_description": "Plan, coordinate, and lead teams to deliver projects on time and within scope.",
        "description": "Project Managers organize cross-functional teams, manage timelines, budgets, and risks, remove delivery blockers, and ensure high-quality execution from kickoff through final launch.",
        "education_requirements": "Bachelor's in Business, Management, Engineering, IT, or PMP/CAPM/Scrum certifications",
        "preferred_degrees": ["Management", "Business", "MBA", "BBA", "Engineering", "Computer Science", "B.Tech"],
        "salary_min": 78000,
        "salary_max": 148000,
        "growth_outlook": "High (+12%)",
        "growth_description": "Every growing organization needs strong delivery leaders to coordinate complex initiatives.",
        "responsibilities": [
            "Define project scope, milestones, budgets, and resource plans",
            "Facilitate Agile/Scrum ceremonies and track sprint velocity",
            "Mitigate risks, resolve blockers, and align stakeholders",
            "Report progress metrics clearly to executives and clients",
        ],
        "interest_tags": ["Management", "Business"],
        "trait_profile": {"logical_thinking": 0.75, "creativity": 0.65, "technical_interest": 0.55, "communication": 0.96, "leadership": 0.98, "problem_solving": 0.88, "analytical_skills": 0.8, "teamwork": 0.96},
        "work_environments": ["Hybrid", "On-site", "Remote"],
        "demand_score": 89,
        "skills": [
            ("Project Management", 0.98, 5, True), ("Agile & Scrum", 0.9, 4, True),
            ("Stakeholder Management", 0.92, 4, True), ("Leadership", 0.95, 4, True),
            ("Communication", 0.95, 4, True), ("Time Management", 0.9, 4, True),
            ("Business Analysis", 0.75, 3, False), ("Teamwork", 0.9, 4, True),
        ],
    },
]

# 25 rich multiple-choice assessment questions across 10 dimensions
ASSESSMENT_QUESTIONS = [
    ("When you encounter a complex problem, what is your natural first instinct?", "logical_thinking", [
        {"label": "Break it down into logical steps and analyze cause-and-effect", "value": "A", "scores": {"logical_thinking": 5, "analytical_skills": 4}},
        {"label": "Brainstorm unconventional, creative alternatives", "value": "B", "scores": {"creativity": 5, "problem_solving": 3}},
        {"label": "Discuss it with peers to gather different viewpoints", "value": "C", "scores": {"teamwork": 5, "communication": 4}},
        {"label": "Take charge and organize a plan of action", "value": "D", "scores": {"leadership": 5, "problem_solving": 4}},
    ]),
    ("Which type of college project excites you the most?", "technical_interest", [
        {"label": "Building an app, website, or automation script from scratch", "value": "A", "scores": {"technical_interest": 5, "logical_thinking": 4}},
        {"label": "Designing an intuitive visual brand, poster, or app prototype", "value": "B", "scores": {"creativity": 5, "technical_interest": 2}},
        {"label": "Analyzing survey/sales datasets to uncover hidden trends", "value": "C", "scores": {"analytical_skills": 5, "logical_thinking": 4}},
        {"label": "Leading a group presentation or business case competition", "value": "D", "scores": {"leadership": 5, "communication": 4}},
    ]),
    ("How do you feel about writing code or working closely with technical tools?", "technical_interest", [
        {"label": "I love it and could spend hours debugging and optimizing", "value": "A", "scores": {"technical_interest": 5, "problem_solving": 4}},
        {"label": "I enjoy using tools when they serve analysis or research", "value": "B", "scores": {"technical_interest": 4, "analytical_skills": 4}},
        {"label": "I prefer visual or no-code tools that let me create quickly", "value": "C", "scores": {"creativity": 4, "technical_interest": 2}},
        {"label": "I prefer working with people, strategy, and communication", "value": "D", "scores": {"communication": 5, "leadership": 4}},
    ]),
    ("In a team assignment, which role do you naturally gravitate toward?", "teamwork", [
        {"label": "The coordinator who assigns tasks and tracks deadlines", "value": "A", "scores": {"leadership": 5, "teamwork": 4}},
        {"label": "The builder who executes the core technical or analytical work", "value": "B", "scores": {"technical_interest": 4, "logical_thinking": 5}},
        {"label": "The presenter who explains ideas clearly and pitches results", "value": "C", "scores": {"communication": 5, "teamwork": 4}},
        {"label": "The creative mind who designs visuals and polishes delivery", "value": "D", "scores": {"creativity": 5, "teamwork": 3}},
    ]),
    ("What kind of daily work keeps you most energized?", "working_preferences", [
        {"label": "Deep focus solving technical puzzles independently", "value": "A", "scores": {"logical_thinking": 5, "problem_solving": 5, "technical_interest": 4}},
        {"label": "Exploring patterns, statistics, and answering 'why?' with data", "value": "B", "scores": {"analytical_skills": 5, "logical_thinking": 4}},
        {"label": "Collaborating closely with stakeholders, teams, or clients", "value": "C", "scores": {"communication": 5, "teamwork": 5}},
        {"label": "Crafting visual stories, interfaces, or original concepts", "value": "D", "scores": {"creativity": 5, "communication": 3}},
    ]),
    ("How confident are you explaining complex ideas to a non-technical audience?", "communication", [
        {"label": "Very confident — I love teaching and simplifying concepts", "value": "A", "scores": {"communication": 5, "leadership": 3}},
        {"label": "Comfortable when supported by charts, slides, or demos", "value": "B", "scores": {"communication": 4, "analytical_skills": 4}},
        {"label": "Prefer written documentation and concise summaries", "value": "C", "scores": {"communication": 3, "logical_thinking": 4}},
        {"label": "I prefer letting my work or code speak for itself", "value": "D", "scores": {"technical_interest": 4, "problem_solving": 3}},
    ]),
    ("Which achievement would make you proudest five years from now?", "personality", [
        {"label": "Architecting software or AI used by millions of people", "value": "A", "scores": {"technical_interest": 5, "problem_solving": 5}},
        {"label": "Leading a high-performing department or launching a product", "value": "B", "scores": {"leadership": 5, "communication": 4}},
        {"label": "Winning recognition for iconic design or creative campaigns", "value": "C", "scores": {"creativity": 5, "communication": 3}},
        {"label": "Mentoring hundreds of students or publishing impactful research", "value": "D", "scores": {"communication": 5, "analytical_skills": 4}},
    ]),
    ("When evaluating a new decision, what matters most to you?", "analytical_skills", [
        {"label": "Hard evidence, metrics, and statistical proof", "value": "A", "scores": {"analytical_skills": 5, "logical_thinking": 4}},
        {"label": "User empathy, aesthetics, and human experience", "value": "B", "scores": {"creativity": 4, "communication": 4}},
        {"label": "Risk reduction, security, and long-term reliability", "value": "C", "scores": {"logical_thinking": 5, "technical_interest": 4}},
        {"label": "Team alignment, timeline, and business impact", "value": "D", "scores": {"leadership": 5, "teamwork": 4}},
    ]),
    ("How do you react when a plan suddenly fails before a deadline?", "problem_solving", [
        {"label": "Systematically trace the root cause and fix it step by step", "value": "A", "scores": {"problem_solving": 5, "logical_thinking": 5}},
        {"label": "Improvise a clever workaround to keep things moving", "value": "B", "scores": {"creativity": 5, "problem_solving": 4}},
        {"label": "Rally the team, redistribute tasks, and keep morale high", "value": "C", "scores": {"leadership": 5, "teamwork": 5}},
        {"label": "Communicate transparently with stakeholders about options", "value": "D", "scores": {"communication": 5, "leadership": 3}},
    ]),
    ("Which subject area did you enjoy most during your studies?", "analytical_skills", [
        {"label": "Mathematics, Statistics, or Quantitative Analysis", "value": "A", "scores": {"analytical_skills": 5, "logical_thinking": 5}},
        {"label": "Computer Programming, Electronics, or Engineering", "value": "B", "scores": {"technical_interest": 5, "problem_solving": 4}},
        {"label": "Visual Arts, Design, Literature, or Media", "value": "C", "scores": {"creativity": 5, "communication": 3}},
        {"label": "Business Studies, Economics, Psychology, or Education", "value": "D", "scores": {"communication": 4, "leadership": 4}},
    ]),
    ("Which environment feels like the best match for your productivity?", "working_preferences", [
        {"label": "Quiet focused space with minimal interruptions", "value": "A", "scores": {"logical_thinking": 4, "technical_interest": 4}},
        {"label": "Collaborative studio with whiteboards and open critique", "value": "B", "scores": {"creativity": 5, "teamwork": 4}},
        {"label": "Fast-paced team room coordinating across departments", "value": "C", "scores": {"leadership": 5, "communication": 4}},
        {"label": "Interactive classroom, workshop, or mentoring setting", "value": "D", "scores": {"communication": 5, "teamwork": 4}},
    ]),
    ("How do you approach learning a brand-new skill?", "personality", [
        {"label": "Build a hands-on project immediately and learn by fixing errors", "value": "A", "scores": {"problem_solving": 5, "technical_interest": 4}},
        {"label": "Study theory, fundamentals, and structured documentation first", "value": "B", "scores": {"analytical_skills": 5, "logical_thinking": 4}},
        {"label": "Explore inspiring examples and experiment creatively", "value": "C", "scores": {"creativity": 5, "problem_solving": 3}},
        {"label": "Join a study group or learn from a mentor/instructor", "value": "D", "scores": {"teamwork": 5, "communication": 4}},
    ]),
    ("What kind of puzzle or game appeals to you most?", "logical_thinking", [
        {"label": "Chess, Sudoku, coding challenges, or logic riddles", "value": "A", "scores": {"logical_thinking": 5, "analytical_skills": 4}},
        {"label": "Strategy simulations and resource management games", "value": "B", "scores": {"leadership": 4, "analytical_skills": 5}},
        {"label": "Creative sandbox, storytelling, or visual design challenges", "value": "C", "scores": {"creativity": 5, "problem_solving": 3}},
        {"label": "Team trivia, debate, or cooperative multiplayer games", "value": "D", "scores": {"teamwork": 5, "communication": 5}},
    ]),
    ("How comfortable are you taking responsibility for a group's final outcome?", "leadership", [
        {"label": "Very comfortable — I thrive when leading accountability", "value": "A", "scores": {"leadership": 5, "communication": 4}},
        {"label": "Happy to co-lead on the technical or analytical side", "value": "B", "scores": {"leadership": 3, "technical_interest": 4}},
        {"label": "Prefer owning my individual craft without managing others", "value": "C", "scores": {"problem_solving": 4, "creativity": 3}},
        {"label": "Prefer supporting peers and fostering team harmony", "value": "D", "scores": {"teamwork": 5, "communication": 4}},
    ]),
    ("Which task would you happily volunteer for at a student club?", "creativity", [
        {"label": "Designing the website, app, or automation bots", "value": "A", "scores": {"technical_interest": 5, "logical_thinking": 4}},
        {"label": "Creating brand graphics, reels, and event posters", "value": "B", "scores": {"creativity": 5, "communication": 3}},
        {"label": "Managing budgets, sponsorships, and event logistics", "value": "C", "scores": {"leadership": 5, "analytical_skills": 4}},
        {"label": "Hosting workshops, anchoring events, or teaching juniors", "value": "D", "scores": {"communication": 5, "leadership": 4}},
    ]),
    ("How do you feel about cybersecurity, privacy, and finding system weaknesses?", "technical_interest", [
        {"label": "Fascinating — I enjoy protecting systems and spotting flaws", "value": "A", "scores": {"technical_interest": 5, "logical_thinking": 5, "problem_solving": 5}},
        {"label": "Moderately interested as part of broader engineering", "value": "B", "scores": {"technical_interest": 4, "analytical_skills": 3}},
        {"label": "I prefer building visible features rather than defensive checks", "value": "C", "scores": {"creativity": 4, "technical_interest": 3}},
        {"label": "Not really my focus area", "value": "D", "scores": {"communication": 3, "creativity": 3}},
    ]),
    ("When reviewing a spreadsheet or dashboard full of numbers, you:", "analytical_skills", [
        {"label": "Immediately spot trends, outliers, and questions to test", "value": "A", "scores": {"analytical_skills": 5, "logical_thinking": 4}},
        {"label": "Think about how to redesign it so anyone understands it at a glance", "value": "B", "scores": {"creativity": 4, "communication": 4}},
        {"label": "Ask how those metrics should shape next quarter's strategy", "value": "C", "scores": {"leadership": 4, "analytical_skills": 4}},
        {"label": "Feel overwhelmed and prefer qualitative discussions", "value": "D", "scores": {"communication": 4, "creativity": 3}},
    ]),
    ("How important is visual polish and aesthetics in things you create?", "creativity", [
        {"label": "Essential — spacing, typography, and feel define quality", "value": "A", "scores": {"creativity": 5, "communication": 3}},
        {"label": "Important, though secondary to speed and usability", "value": "B", "scores": {"creativity": 4, "technical_interest": 3}},
        {"label": "Nice to have, as long as the logic and data are solid", "value": "C", "scores": {"logical_thinking": 4, "analytical_skills": 4}},
        {"label": "I focus mostly on clarity, structure, and results", "value": "D", "scores": {"leadership": 4, "problem_solving": 4}},
    ]),
    ("How do you prefer to resolve a disagreement within a team?", "teamwork", [
        {"label": "Facilitate open dialogue until everyone feels heard", "value": "A", "scores": {"communication": 5, "teamwork": 5}},
        {"label": "Compare both options objectively using data or tests", "value": "B", "scores": {"analytical_skills": 5, "logical_thinking": 4}},
        {"label": "Propose a practical compromise and keep momentum going", "value": "C", "scores": {"leadership": 5, "problem_solving": 4}},
        {"label": "Prototype both ideas briefly to see which works best", "value": "D", "scores": {"creativity": 4, "technical_interest": 4}},
    ]),
    ("Which future technology trend intrigues you most?", "technical_interest", [
        {"label": "Generative AI, robotics, and machine learning", "value": "A", "scores": {"technical_interest": 5, "analytical_skills": 5}},
        {"label": "Cloud infrastructure, automation, and cybersecurity", "value": "B", "scores": {"technical_interest": 5, "logical_thinking": 4}},
        {"label": "Interactive web, AR/VR, and human-centered interfaces", "value": "C", "scores": {"creativity": 5, "technical_interest": 4}},
        {"label": "Digital commerce, edtech, and creator-economy platforms", "value": "D", "scores": {"communication": 4, "leadership": 4}},
    ]),
    ("How do you handle repetitive, detail-heavy tasks?", "personality", [
        {"label": "I automate them with a script or formula right away", "value": "A", "scores": {"technical_interest": 5, "problem_solving": 5}},
        {"label": "I build a clear checklist to keep accuracy near 100%", "value": "B", "scores": {"logical_thinking": 4, "analytical_skills": 4}},
        {"label": "I delegate or streamline the workflow across the team", "value": "C", "scores": {"leadership": 4, "teamwork": 4}},
        {"label": "I find ways to make them visually engaging and fresh", "value": "D", "scores": {"creativity": 4, "communication": 3}},
    ]),
    ("Which statement best describes your communication style?", "communication", [
        {"label": "Energetic storyteller who enjoys persuading and presenting", "value": "A", "scores": {"communication": 5, "leadership": 4}},
        {"label": "Patient explainer who loves helping others understand", "value": "B", "scores": {"communication": 5, "teamwork": 4}},
        {"label": "Clear, concise, and backed by structured bullet points", "value": "C", "scores": {"analytical_skills": 4, "logical_thinking": 4}},
        {"label": "Thoughtful listener who shares ideas mostly after reflection", "value": "D", "scores": {"problem_solving": 4, "analytical_skills": 3}},
    ]),
    ("If given a free weekend to build something, you'd choose:", "problem_solving", [
        {"label": "A working AI/data tool or full-stack side project", "value": "A", "scores": {"technical_interest": 5, "problem_solving": 5}},
        {"label": "A redesign portfolio or creative short-form brand concept", "value": "B", "scores": {"creativity": 5, "communication": 3}},
        {"label": "A mini online store or marketing campaign experiment", "value": "C", "scores": {"leadership": 4, "analytical_skills": 4}},
        {"label": "A tutorial, study guide, or community workshop", "value": "D", "scores": {"communication": 5, "teamwork": 4}},
    ]),
    ("Which aspect of a job matters most for your long-term satisfaction?", "working_preferences", [
        {"label": "Continuous technical mastery and solving hard challenges", "value": "A", "scores": {"technical_interest": 5, "problem_solving": 5}},
        {"label": "Creative freedom and seeing your visual ideas come alive", "value": "B", "scores": {"creativity": 5, "communication": 3}},
        {"label": "Strategic influence, leadership growth, and team impact", "value": "C", "scores": {"leadership": 5, "communication": 4}},
        {"label": "Stability, clarity, and meaningful service to others", "value": "D", "scores": {"teamwork": 4, "analytical_skills": 3}},
    ]),
    ("How do you feel about presenting quarterly KPIs to executives?", "leadership", [
        {"label": "Excited — I enjoy turning insights into executive action", "value": "A", "scores": {"leadership": 5, "communication": 5, "analytical_skills": 4}},
        {"label": "Comfortable if I built the underlying analysis myself", "value": "B", "scores": {"analytical_skills": 5, "communication": 3}},
        {"label": "Prefer designing the visual deck rather than presenting", "value": "C", "scores": {"creativity": 5, "teamwork": 3}},
        {"label": "Prefer working behind the scenes on engineering delivery", "value": "D", "scores": {"technical_interest": 5, "logical_thinking": 4}},
    ]),
]

# Real, verified canonical URLs only
COURSES_DATA = [
    ("CS50's Introduction to Computer Science", "edX / Harvard", "Foundational computer science covering algorithms, C, Python, SQL, and web development.", "Beginner", "12 weeks", "https://cs50.harvard.edu/x/", ["Python", "SQL", "Data Structures & Algorithms", "HTML/CSS"], True, 4.9, ["Software Developer", "Web Developer", "Data Scientist"]),
    ("The Odin Project - Full Stack JavaScript", "The Odin Project", "Project-based open-source curriculum mastering HTML, CSS, JavaScript, React, Node.js, and Git.", "Beginner", "24 weeks", "https://www.theodinproject.com/", ["HTML/CSS", "JavaScript", "React", "Node.js", "Git"], True, 4.9, ["Web Developer", "Software Developer"]),
    ("Responsive Web Design Certification", "freeCodeCamp", "Hands-on HTML5, CSS3, Flexbox, Grid, and accessible responsive web design projects.", "Beginner", "8 weeks", "https://www.freecodecamp.org/learn/2022/responsive-web-design/", ["HTML/CSS", "UI Design"], True, 4.8, ["Web Developer", "UI/UX Designer"]),
    ("JavaScript Algorithms and Data Structures", "freeCodeCamp", "Core JavaScript, ES6, functional programming, OOP, and algorithmic problem solving.", "Intermediate", "10 weeks", "https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures-v8/", ["JavaScript", "Data Structures & Algorithms"], True, 4.8, ["Web Developer", "Software Developer"]),
    ("Python Learn Track", "Kaggle", "Fast, practical introduction to Python syntax, functions, loops, and working with data.", "Beginner", "2 weeks", "https://www.kaggle.com/learn/python", ["Python"], True, 4.7, ["Data Analyst", "Data Scientist", "AI Engineer", "Software Developer"]),
    ("Intro to Machine Learning", "Kaggle", "Build and validate your first machine learning models using Pandas and Scikit-learn.", "Beginner", "2 weeks", "https://www.kaggle.com/learn/intro-to-machine-learning", ["Machine Learning", "Python", "Scikit-learn", "Pandas & NumPy"], True, 4.8, ["Data Scientist", "Machine Learning Engineer", "AI Engineer"]),
    ("Pandas Data Manipulation", "Kaggle", "Hands-on exercises covering DataFrames, indexing, grouping, cleaning, and merging datasets.", "Beginner", "2 weeks", "https://www.kaggle.com/learn/pandas", ["Pandas & NumPy", "Python", "Analytical Thinking"], True, 4.8, ["Data Analyst", "Data Scientist"]),
    ("Intro to SQL", "Kaggle", "Learn SQL querying, SELECT, GROUP BY, JOINs, and BigQuery analytics on real datasets.", "Beginner", "2 weeks", "https://www.kaggle.com/learn/intro-to-sql", ["SQL", "Database Design"], True, 4.8, ["Data Analyst", "Data Scientist", "Database Administrator", "Business Analyst"]),
    ("Data Visualization with Seaborn", "Kaggle", "Create clear, informative charts and statistical visualizations to communicate insights.", "Beginner", "1 week", "https://www.kaggle.com/learn/data-visualization", ["Data Visualization", "Python"], True, 4.7, ["Data Analyst", "Data Scientist"]),
    ("Google Data Analytics Professional Certificate", "Coursera", "Comprehensive job-ready program covering spreadsheets, SQL, R, Tableau, and data cleaning.", "Beginner", "24 weeks", "https://www.coursera.org/professional-certificates/google-data-analytics", ["Excel", "SQL", "Tableau", "Data Visualization", "R"], False, 4.8, ["Data Analyst", "Business Analyst"]),
    ("Microsoft Power BI Data Analyst Path", "Microsoft Learn", "Official Microsoft path to prepare, model, visualize, and analyze business data with Power BI.", "Beginner", "6 weeks", "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/", ["Power BI", "Data Visualization", "Excel"], True, 4.8, ["Data Analyst", "Business Analyst"]),
    ("Machine Learning Specialization", "Coursera", "Andrew Ng's acclaimed specialization on supervised, unsupervised learning, and neural networks.", "Intermediate", "12 weeks", "https://www.coursera.org/specializations/machine-learning-introduction", ["Machine Learning", "Python", "Statistics", "Scikit-learn"], False, 4.9, ["Machine Learning Engineer", "Data Scientist", "AI Engineer"]),
    ("Deep Learning Specialization", "Coursera", "Master neural networks, CNNs, RNNs, sequence models, and optimization techniques.", "Advanced", "16 weeks", "https://www.coursera.org/specializations/deep-learning", ["Deep Learning", "Python", "NLP", "PyTorch / TensorFlow"], False, 4.9, ["AI Engineer", "Machine Learning Engineer", "Data Scientist"]),
    ("Practical Deep Learning for Coders", "fast.ai", "Top-down hands-on deep learning course covering vision, NLP, and deploying models with PyTorch.", "Intermediate", "10 weeks", "https://course.fast.ai/", ["Deep Learning", "PyTorch / TensorFlow", "Python", "NLP"], True, 4.9, ["AI Engineer", "Machine Learning Engineer"]),
    ("Hugging Face NLP Course", "Hugging Face", "Build and fine-tune transformer models for modern natural language processing tasks.", "Intermediate", "6 weeks", "https://huggingface.co/learn/nlp-course", ["NLP", "Deep Learning", "Python"], True, 4.8, ["AI Engineer", "Machine Learning Engineer"]),
    ("Google Cybersecurity Professional Certificate", "Coursera", "Learn network security, Linux, SQL, SIEM tools, Python automation, and incident response.", "Beginner", "24 weeks", "https://www.coursera.org/professional-certificates/google-cybersecurity", ["Cybersecurity", "Linux", "Networking", "SIEM & Threat Analysis", "Python"], False, 4.8, ["Cybersecurity Analyst", "Network Engineer"]),
    ("Cisco Networking Academy - Cybersecurity & CCNA", "Cisco", "Official Cisco training for networking fundamentals, routing, switching, and cyber defense.", "Beginner", "12 weeks", "https://www.netacad.com/", ["Networking", "Cybersecurity", "Linux"], True, 4.8, ["Network Engineer", "Cybersecurity Analyst", "Cloud Engineer"]),
    ("AWS Skill Builder Cloud Foundations", "AWS", "Official AWS training library for cloud architecture, IAM, EC2, S3, and cloud practitioner prep.", "Beginner", "8 weeks", "https://skillbuilder.aws/", ["AWS", "Networking", "CI/CD"], True, 4.8, ["Cloud Engineer", "Software Developer", "Machine Learning Engineer"]),
    ("Microsoft Azure Fundamentals", "Microsoft Learn", "Learn cloud concepts, Azure core services, security, pricing, and governance.", "Beginner", "4 weeks", "https://learn.microsoft.com/en-us/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/", ["Azure", "Networking"], True, 4.7, ["Cloud Engineer", "Database Administrator"]),
    ("Docker Official Get Started Guide", "Docker Docs", "Practical containerization fundamentals: images, Dockerfiles, Compose, and deployment.", "Beginner", "3 weeks", "https://docs.docker.com/get-started/", ["Docker", "Linux", "CI/CD"], True, 4.7, ["Cloud Engineer", "Machine Learning Engineer", "Software Developer"]),
    ("Kubernetes Interactive Basics", "Kubernetes.io", "Official documentation and tutorials for orchestrating containerized workloads at scale.", "Intermediate", "6 weeks", "https://kubernetes.io/docs/tutorials/kubernetes-basics/", ["Kubernetes", "Docker", "CI/CD"], True, 4.7, ["Cloud Engineer", "Machine Learning Engineer"]),
    ("Google UX Design Professional Certificate", "Coursera", "Master UX research, wireframing, prototyping in Figma, usability testing, and portfolio building.", "Beginner", "24 weeks", "https://www.coursera.org/professional-certificates/google-ux-design", ["UX Research", "UI Design", "Figma", "Wireframing & Prototyping"], False, 4.8, ["UI/UX Designer", "Web Developer"]),
    ("Figma Learn Design Basics", "Figma", "Official interactive tutorials on frames, auto-layout, components, prototyping, and design systems.", "Beginner", "3 weeks", "https://help.figma.com/hc/en-us/categories/360002051613-Get-started", ["Figma", "UI Design", "Wireframing & Prototyping"], True, 4.8, ["UI/UX Designer", "Graphic Designer"]),
    ("Adobe Creative Cloud Tutorials", "Adobe", "Official guided tutorials for Photoshop, Illustrator, branding layouts, and visual design.", "Beginner", "6 weeks", "https://www.adobe.com/learn.html", ["Adobe Photoshop", "Adobe Illustrator", "Typography & Color Theory", "Branding"], True, 4.7, ["Graphic Designer", "Digital Marketing Specialist"]),
    ("Google Digital Marketing & E-commerce Certificate", "Coursera", "Learn SEO, email marketing, social media campaigns, analytics, and e-commerce growth.", "Beginner", "20 weeks", "https://www.coursera.org/professional-certificates/google-digital-marketing-ecommerce", ["SEO", "Social Media Marketing", "Content Strategy", "Google Analytics"], False, 4.8, ["Digital Marketing Specialist"]),
    ("Google Analytics Academy", "Google Skillshop", "Official training on GA4 tracking, attribution, conversion funnels, and campaign reporting.", "Beginner", "3 weeks", "https://skillshop.withgoogle.com/", ["Google Analytics", "SEO"], True, 4.7, ["Digital Marketing Specialist", "Business Analyst"]),
    ("Google Project Management Certificate", "Coursera", "End-to-end project planning, Agile & Scrum, risk management, and stakeholder communication.", "Beginner", "20 weeks", "https://www.coursera.org/professional-certificates/google-project-management", ["Project Management", "Agile & Scrum", "Stakeholder Management", "Leadership"], False, 4.8, ["Project Manager", "Business Analyst"]),
    ("SQLBolt Interactive SQL Lessons", "SQLBolt", "Fast interactive browser-based exercises mastering SQL queries, joins, aggregates, and schemas.", "Beginner", "2 weeks", "https://sqlbolt.com/", ["SQL", "MySQL", "PostgreSQL"], True, 4.8, ["Database Administrator", "Data Analyst", "Business Analyst"]),
    ("PostgreSQL Official Tutorial", "PostgreSQL.org", "Learn relational modeling, indexing, transactions, performance, and SQL administration.", "Intermediate", "5 weeks", "https://www.postgresql.org/docs/current/tutorial.html", ["PostgreSQL", "Database Design", "SQL"], True, 4.7, ["Database Administrator", "Software Developer"]),
    ("Excel Data Analysis Training", "Microsoft Support", "Official Microsoft Excel learning center covering formulas, PivotTables, lookups, and charts.", "Beginner", "3 weeks", "https://support.microsoft.com/en-us/excel", ["Excel", "Analytical Thinking"], True, 4.7, ["Data Analyst", "Business Analyst", "Project Manager"]),
    ("MDN Web Docs - Learn Web Development", "Mozilla MDN", "Authoritative developer learning pathway for HTML, CSS, JavaScript, accessibility, and web APIs.", "Beginner", "12 weeks", "https://developer.mozilla.org/en-US/docs/Learn", ["HTML/CSS", "JavaScript", "REST APIs"], True, 4.9, ["Web Developer", "Software Developer"]),
    ("Khan Academy - Teaching, Statistics & Foundations", "Khan Academy", "Structured free courses across statistics, algebra, economics, computing, and educator prep.", "Beginner", "8 weeks", "https://www.khanacademy.org/", ["Statistics", "Curriculum Design", "Analytical Thinking"], True, 4.8, ["Teacher", "Data Analyst", "Data Scientist"]),
    ("Statistics & Probability (MIT OpenCourseWare)", "MIT OCW", "University-grade mathematics, probability, and statistical inference lectures and problem sets.", "Intermediate", "10 weeks", "https://ocw.mit.edu/", ["Statistics", "Analytical Thinking", "Research"], True, 4.9, ["Data Scientist", "AI Engineer", "Teacher"]),
    ("Scrum Guide & Agile Fundamentals", "Scrum.org", "Official guide to Scrum framework, roles, sprints, backlogs, and iterative product delivery.", "Beginner", "2 weeks", "https://www.scrum.org/resources/what-is-scrum", ["Agile & Scrum", "Project Management", "Teamwork"], True, 4.7, ["Project Manager", "Business Analyst", "Software Developer"]),
    ("Git & GitHub Official Handbook", "GitHub Docs", "Learn version control, branching, pull requests, code reviews, and collaborative workflows.", "Beginner", "2 weeks", "https://docs.github.com/en/get-started", ["Git", "Teamwork"], True, 4.8, ["Software Developer", "Web Developer", "Cloud Engineer", "Data Scientist"]),
]

# Custom 8-step roadmaps per career
ROADMAPS_DATA = {
    "Data Analyst": [
        ("Learn Excel", "Master formulas, PivotTables, XLOOKUP, data cleaning, and basic business charting.", "2-3 weeks", "Foundation"),
        ("Learn SQL", "Write SELECT, JOIN, GROUP BY, CTEs, and window functions to query real databases.", "3-4 weeks", "Foundation"),
        ("Learn Python", "Use Python, Pandas, and NumPy to clean, transform, and analyze larger datasets.", "4-5 weeks", "Core Skills"),
        ("Learn Power BI or Tableau", "Build interactive KPI dashboards with clear storytelling and visual hierarchy.", "3-4 weeks", "Core Skills"),
        ("Build Practical Projects", "Analyze 3 real public datasets (sales, churn, operations) with documented insights.", "4 weeks", "Portfolio"),
        ("Create a Professional Portfolio", "Publish dashboards, GitHub notebooks, and concise case studies on LinkedIn.", "2 weeks", "Portfolio"),
        ("Prepare for Interviews", "Practice SQL live coding, Excel tests, statistics fundamentals, and business cases.", "3 weeks", "Career Prep"),
        ("Apply for Internships & Jobs", "Tailor your resume to job descriptions, network with analysts, and apply consistently.", "Ongoing", "Launch"),
    ],
    "Software Developer": [
        ("Master Programming Fundamentals", "Build strong fluency in Python, Java, or JavaScript including OOP and debugging.", "4-6 weeks", "Foundation"),
        ("Learn Data Structures & Algorithms", "Practice arrays, trees, graphs, dynamic programming, and time complexity analysis.", "6-8 weeks", "Foundation"),
        ("Learn Git, Databases & SQL", "Master version control, relational schema design, and SQL query optimization.", "3-4 weeks", "Core Skills"),
        ("Build Backend APIs", "Create secure REST APIs with authentication, validation, and testing.", "4-5 weeks", "Core Skills"),
        ("Learn Frontend & Deployment", "Connect APIs to a clean UI and deploy projects using Docker and cloud hosting.", "4 weeks", "Core Skills"),
        ("Build 2-3 Full-Stack Projects", "Ship complete, documented applications solving genuine user problems.", "5-6 weeks", "Portfolio"),
        ("System Design & Interview Prep", "Study scalability basics, solve coding interviews, and run mock interviews.", "4 weeks", "Career Prep"),
        ("Apply & Contribute", "Publish a clean GitHub portfolio, tailor resumes, and apply for internships/roles.", "Ongoing", "Launch"),
    ],
    "Data Scientist": [
        ("Master Python & Math Foundations", "Strengthen Python, linear algebra, probability, and descriptive statistics.", "5-6 weeks", "Foundation"),
        ("Learn SQL & Data Wrangling", "Extract and clean messy datasets with SQL, Pandas, and NumPy.", "4 weeks", "Foundation"),
        ("Statistical Inference & Visualization", "Practice hypothesis testing, A/B experiments, and visual storytelling.", "4 weeks", "Core Skills"),
        ("Machine Learning with Scikit-learn", "Train regression, classification, clustering, and ensemble models with validation.", "6 weeks", "Core Skills"),
        ("Deep Learning & Feature Engineering", "Explore neural networks, model explainability, and domain feature design.", "5 weeks", "Specialization"),
        ("Build End-to-End Portfolio Projects", "Complete 3 data science projects with notebooks, metrics, and executive decks.", "5 weeks", "Portfolio"),
        ("Case Studies & Technical Interviews", "Rehearse ML theory, SQL queries, statistics, and product case questions.", "4 weeks", "Career Prep"),
        ("Apply for Internships & Roles", "Share articles/Kaggle solutions, polish your resume, and target data teams.", "Ongoing", "Launch"),
    ],
    "AI Engineer": [
        ("Master Python & Software Engineering", "Build strong Python, APIs, Git, and testing fundamentals.", "4-5 weeks", "Foundation"),
        ("Math & ML Fundamentals", "Understand vectors, probability, gradient descent, and classical ML.", "5 weeks", "Foundation"),
        ("Deep Learning with PyTorch", "Build neural networks, CNNs, and transformers from first principles.", "6 weeks", "Core Skills"),
        ("Master LLMs, NLP & RAG", "Work with embeddings, vector databases, prompt engineering, and evaluation.", "5 weeks", "Core Skills"),
        ("MLOps, Docker & API Deployment", "Serve AI models via FastAPI, Docker, and cloud GPUs/APIs with monitoring.", "4 weeks", "Specialization"),
        ("Build Real AI Applications", "Deploy 2-3 live AI agents or RAG tools with clear latency/cost benchmarks.", "5 weeks", "Portfolio"),
        ("Prepare for AI Engineering Interviews", "Review system design for AI, coding problems, and model trade-offs.", "3-4 weeks", "Career Prep"),
        ("Launch & Network", "Share open-source demos, write technical posts, and apply to AI startups/teams.", "Ongoing", "Launch"),
    ],
    "Machine Learning Engineer": [
        ("Python & CS Fundamentals", "Master clean Python, data structures, OOP, and Linux CLI.", "4-5 weeks", "Foundation"),
        ("SQL, Pandas & Statistics", "Handle data pipelines, exploratory analysis, and statistical validation.", "4 weeks", "Foundation"),
        ("Core Machine Learning", "Master Scikit-learn, XGBoost, cross-validation, and error analysis.", "6 weeks", "Core Skills"),
        ("Deep Learning Frameworks", "Build and fine-tune models with PyTorch or TensorFlow.", "5 weeks", "Core Skills"),
        ("Containerization & Cloud MLOps", "Package models with Docker, CI/CD, Kubernetes, and AWS/Azure.", "5 weeks", "Specialization"),
        ("Production ML Capstone", "Build an automated train-evaluate-deploy-monitor ML pipeline.", "5 weeks", "Portfolio"),
        ("Coding & ML System Design Prep", "Practice algorithmic coding and scalable inference design questions.", "4 weeks", "Career Prep"),
        ("Apply for ML Roles", "Highlight metrics and deployed endpoints on GitHub and your resume.", "Ongoing", "Launch"),
    ],
    "Cybersecurity Analyst": [
        ("IT, OS & Linux Fundamentals", "Learn Windows/Linux administration, processes, logs, and permissions.", "4 weeks", "Foundation"),
        ("Computer Networking Mastery", "Master TCP/IP, DNS, HTTP, firewalls, VPNs, and packet analysis.", "5 weeks", "Foundation"),
        ("Security Fundamentals", "Study CIA triad, encryption, IAM, OWASP Top 10, and threat modeling.", "4 weeks", "Core Skills"),
        ("Hands-On Labs & SIEM Tools", "Practice log monitoring, incident response, and Wireshark/SIEM alerts.", "5 weeks", "Core Skills"),
        ("Python & Scripting Automation", "Automate log parsing, scanning, and alert triage workflows.", "3-4 weeks", "Specialization"),
        ("Ethical Hacking & Vulnerability Labs", "Complete TryHackMe/HackTheBox defensive & blue-team labs.", "5 weeks", "Portfolio"),
        ("Certification & Interview Prep", "Prepare for CompTIA Security+ and scenario-based SOC interviews.", "4-6 weeks", "Career Prep"),
        ("Apply for SOC & Security Roles", "Document home lab write-ups and apply for analyst internships/jobs.", "Ongoing", "Launch"),
    ],
    "Web Developer": [
        ("HTML5, CSS3 & Responsive Layouts", "Master semantic HTML, Flexbox, CSS Grid, and accessibility basics.", "3-4 weeks", "Foundation"),
        ("JavaScript Essentials", "Learn DOM manipulation, async/await, fetch APIs, and modern ES6+.", "5 weeks", "Foundation"),
        ("Git & Developer Tooling", "Use Git, GitHub, browser DevTools, and package managers confidently.", "2 weeks", "Foundation"),
        ("Frontend Framework (React)", "Build reusable components, state management, routing, and Tailwind UI.", "5-6 weeks", "Core Skills"),
        ("Backend & Databases", "Learn Node.js/FastAPI, REST APIs, authentication, and SQL/MongoDB.", "5 weeks", "Core Skills"),
        ("Build & Deploy Full-Stack Apps", "Ship 3 responsive live apps with READMEs, screenshots, and CI/CD.", "5 weeks", "Portfolio"),
        ("Performance & Interview Prep", "Review web performance, JS internals, and practical coding tests.", "3 weeks", "Career Prep"),
        ("Apply & Freelance", "Launch a personal portfolio site and apply to frontend/full-stack roles.", "Ongoing", "Launch"),
    ],
    "UI/UX Designer": [
        ("Learn Design Principles", "Master hierarchy, contrast, spacing, typography, and color theory.", "3 weeks", "Foundation"),
        ("UX Research Fundamentals", "Practice user interviews, personas, empathy maps, and problem framing.", "3-4 weeks", "Foundation"),
        ("Master Figma", "Build wireframes, auto-layout screens, components, and clickable prototypes.", "4-5 weeks", "Core Skills"),
        ("Usability Testing & Iteration", "Run user tests, synthesize feedback, and refine flows objectively.", "3 weeks", "Core Skills"),
        ("Build Design Systems", "Create tokens, reusable UI kits, and accessibility-compliant patterns.", "3-4 weeks", "Specialization"),
        ("Create 3 UX Case Studies", "Document end-to-end process from research problem to final prototype.", "5-6 weeks", "Portfolio"),
        ("Portfolio Review & Interviews", "Practice whiteboard challenges and clear design rationale presentations.", "3 weeks", "Career Prep"),
        ("Apply for Product/UX Roles", "Share case studies on your site/Behance/LinkedIn and apply consistently.", "Ongoing", "Launch"),
    ],
    "Cloud Engineer": [
        ("Linux & Networking Basics", "Master CLI, SSH, bash scripting, DNS, VPCs, and HTTP protocols.", "4 weeks", "Foundation"),
        ("Learn a Cloud Platform (AWS/Azure)", "Study compute, storage, IAM security, networking, and managed DBs.", "5-6 weeks", "Core Skills"),
        ("Docker & Containerization", "Containerize apps with Dockerfiles, networking, and Docker Compose.", "3 weeks", "Core Skills"),
        ("Infrastructure as Code (Terraform)", "Automate reproducible cloud stacks safely using version-controlled code.", "4 weeks", "Specialization"),
        ("CI/CD & Kubernetes", "Set up automated build/deploy pipelines and orchestrate resilient clusters.", "5 weeks", "Specialization"),
        ("Build Cloud Architecture Projects", "Deploy a scalable multi-tier app with monitoring and cost optimization.", "4 weeks", "Portfolio"),
        ("Cloud Certification Prep", "Target AWS Solutions Architect Associate or Azure Administrator.", "4-5 weeks", "Career Prep"),
        ("Apply for Cloud/DevOps Roles", "Publish architecture diagrams and Terraform repos on GitHub.", "Ongoing", "Launch"),
    ],
    "Business Analyst": [
        ("Master Excel & Business Math", "Learn financial metrics, PivotTables, forecasting, and modeling.", "3 weeks", "Foundation"),
        ("Learn SQL & Data Querying", "Pull business data directly from relational databases with accuracy.", "3-4 weeks", "Foundation"),
        ("Business Process Modeling", "Map workflows, spot bottlenecks, and write crisp requirement specs (BRD/FRD).", "4 weeks", "Core Skills"),
        ("Dashboards with Power BI / Tableau", "Build KPI dashboards tailored for executives and department leads.", "3-4 weeks", "Core Skills"),
        ("Agile, Scrum & User Stories", "Learn backlog grooming, acceptance criteria, and stakeholder alignment.", "3 weeks", "Core Skills"),
        ("Complete Case Study Portfolio", "Publish 2-3 end-to-end business optimization & dashboard case studies.", "4 weeks", "Portfolio"),
        ("Case & Behavioral Interviews", "Practice estimation, requirements elicitation, and STAR storytelling.", "3 weeks", "Career Prep"),
        ("Apply for Analyst Roles", "Connect with BA mentors and target IT, consulting, and finance teams.", "Ongoing", "Launch"),
    ],
    "Digital Marketing Specialist": [
        ("Marketing & Funnel Fundamentals", "Understand audience personas, value propositions, and buyer journeys.", "2-3 weeks", "Foundation"),
        ("Master SEO & Content Strategy", "Learn keyword research, on-page SEO, editorial planning, and copywriting.", "4 weeks", "Core Skills"),
        ("Social Media & Brand Storytelling", "Create engaging multi-format campaigns and community engagement plans.", "3-4 weeks", "Core Skills"),
        ("Google Analytics & Paid Ads", "Measure traffic, attribution, ROAS, and run structured A/B experiments.", "4 weeks", "Core Skills"),
        ("Email Marketing & Conversion", "Build automated nurture flows and optimize high-converting landing pages.", "3 weeks", "Specialization"),
        ("Run Real Campaign Projects", "Grow a mock brand, personal blog, or student club with tracked metrics.", "4-5 weeks", "Portfolio"),
        ("Certifications & Interview Prep", "Earn Google Skillshop credentials and prepare campaign metric stories.", "2-3 weeks", "Career Prep"),
        ("Apply for Marketing Roles", "Showcase real growth numbers (traffic, CTR, conversions) on your resume.", "Ongoing", "Launch"),
    ],
    "Graphic Designer": [
        ("Visual Design Fundamentals", "Study composition, grid systems, color theory, and visual hierarchy.", "3 weeks", "Foundation"),
        ("Typography Mastery", "Learn font pairing, readability, hierarchy, and expressive type systems.", "2-3 weeks", "Foundation"),
        ("Adobe Photoshop & Illustrator", "Build vector logos, photo composites, print assets, and brand kits.", "5-6 weeks", "Core Skills"),
        ("Digital Design with Figma", "Create responsive social templates, banners, and presentation decks.", "3 weeks", "Core Skills"),
        ("Brand Identity Systems", "Design cohesive style guides covering logo, palette, icons, and tone.", "4 weeks", "Specialization"),
        ("Curate a Strong Portfolio", "Polish 5-6 diverse projects with mockups and short creative rationales.", "4-5 weeks", "Portfolio"),
        ("Critique & Presentation Skills", "Practice explaining design decisions clearly to clients and stakeholders.", "2 weeks", "Career Prep"),
        ("Apply or Start Freelancing", "Publish on Behance/Dribbble/LinkedIn and pitch agencies or startups.", "Ongoing", "Launch"),
    ],
    "Database Administrator": [
        ("Relational Theory & Normalization", "Master ER modeling, keys, constraints, ACID, and normal forms.", "3 weeks", "Foundation"),
        ("Advanced SQL Mastery", "Practice joins, views, triggers, stored procedures, and window functions.", "4 weeks", "Core Skills"),
        ("Administration (MySQL / PostgreSQL)", "Install, configure, monitor, and maintain production DB engines.", "4-5 weeks", "Core Skills"),
        ("Performance Tuning & Indexing", "Read execution plans, optimize slow queries, and manage partitioning.", "4 weeks", "Specialization"),
        ("Backup, Recovery & Security", "Automate backups, replication, failover drills, and role-based access.", "4 weeks", "Specialization"),
        ("Explore Cloud & NoSQL Databases", "Learn MongoDB basics plus managed AWS RDS / Azure SQL services.", "3-4 weeks", "Portfolio"),
        ("Incident Scenarios & Interview Prep", "Rehearse live SQL optimization, recovery planning, and uptime tradeoffs.", "3 weeks", "Career Prep"),
        ("Apply for DBA & Data Infra Roles", "Document benchmarked schema/query labs and pursue relevant certs.", "Ongoing", "Launch"),
    ],
    "Network Engineer": [
        ("Computer Networking Foundations", "Master OSI/TCP-IP models, subnetting, IPv4/IPv6, DNS, and DHCP.", "4 weeks", "Foundation"),
        ("Routing & Switching Labs", "Configure VLANs, OSPF, BGP basics, and switches in Packet Tracer/GNS3.", "5 weeks", "Core Skills"),
        ("Linux & Network Troubleshooting", "Use ping, traceroute, tcpdump, Wireshark, and CLI diagnostics.", "3-4 weeks", "Core Skills"),
        ("Network Security & Firewalls", "Implement ACLs, VPNs, NAT, IDS/IPS, and zero-trust segmentation.", "4 weeks", "Specialization"),
        ("Cloud Networking Basics", "Explore AWS VPCs, load balancers, security groups, and hybrid links.", "3-4 weeks", "Specialization"),
        ("Document Home Lab Topologies", "Build reproducible network labs with diagrams and incident logs.", "4 weeks", "Portfolio"),
        ("CCNA / Certification Prep", "Complete practice exams and hands-on lab troubleshooting drills.", "4-6 weeks", "Career Prep"),
        ("Apply for Network Roles", "Target NOC, ISP, enterprise IT, and cloud networking positions.", "Ongoing", "Launch"),
    ],
    "Teacher": [
        ("Deepen Subject Mastery", "Build clear conceptual fluency and real-world examples in your domain.", "4 weeks", "Foundation"),
        ("Pedagogy & Learning Psychology", "Understand how learners retain knowledge, motivation, and differentiation.", "4 weeks", "Foundation"),
        ("Curriculum & Lesson Planning", "Design structured syllabi, learning objectives, and engaging rubrics.", "4 weeks", "Core Skills"),
        ("Classroom Management & Facilitation", "Practice inclusive communication, pacing, and constructive feedback.", "3-4 weeks", "Core Skills"),
        ("Modern EdTech & Digital Tools", "Use interactive quizzes, slides, LMS platforms, and AI teaching aids.", "3 weeks", "Specialization"),
        ("Practice Teaching & Demo Lessons", "Deliver recorded or peer-reviewed mock lessons and gather feedback.", "4 weeks", "Portfolio"),
        ("Credentials & Interview Prep", "Prepare teaching demos, B.Ed/certification files, and educator resumes.", "4 weeks", "Career Prep"),
        ("Apply to Schools / EdTech", "Explore classrooms, colleges, online tutoring, and instructional roles.", "Ongoing", "Launch"),
    ],
    "Project Manager": [
        ("Project Management Foundations", "Master scope, timeline, budget, risk registers, and stakeholder maps.", "3-4 weeks", "Foundation"),
        ("Agile, Scrum & Kanban", "Learn sprints, ceremonies, backlogs, velocity, and iterative delivery.", "3-4 weeks", "Core Skills"),
        ("Tools & Documentation", "Get fluent in Jira/Trello/Notion, Gantt timelines, and status dashboards.", "3 weeks", "Core Skills"),
        ("Leadership & Communication", "Practice conflict resolution, executive reporting, and facilitation.", "4 weeks", "Core Skills"),
        ("Risk & Budget Management", "Build contingency plans, track KPIs, and manage resource trade-offs.", "3 weeks", "Specialization"),
        ("Lead a Real Project", "Coordinate a capstone, hackathon, or student team end-to-end with metrics.", "5 weeks", "Portfolio"),
        ("CAPM / Scrum Cert & Interviews", "Pursue CAPM/PSM I and prepare STAR-based delivery scenarios.", "4 weeks", "Career Prep"),
        ("Apply for Coordinator / PM Roles", "Highlight delivered outcomes, team size, and schedule success on your resume.", "Ongoing", "Launch"),
    ],
}


def seed_database(db: Session) -> None:
    """Idempotently seeds all required CareerPath AI tables."""
    # 1. Skills
    existing_skills = {s.name: s for s in db.query(Skill).all()}
    for name, cat in SKILLS_DATA:
        if name not in existing_skills:
            obj = Skill(name=name, category=cat)
            db.add(obj)
            existing_skills[name] = obj
    db.flush()

    # 2. Interests
    existing_interests = {i.name: i for i in db.query(Interest).all()}
    for name, desc in INTERESTS_DATA:
        if name not in existing_interests:
            obj = Interest(name=name, description=desc)
            db.add(obj)
            existing_interests[name] = obj
    db.flush()

    # 3. Careers + CareerSkills
    existing_careers = {c.title: c for c in db.query(Career).all()}
    for cdata in CAREERS_DATA:
        if cdata["title"] in existing_careers:
            career = existing_careers[cdata["title"]]
        else:
            career = Career(
                title=cdata["title"],
                slug=cdata["slug"],
                category=cdata["category"],
                short_description=cdata["short_description"],
                description=cdata["description"],
                education_requirements=cdata["education_requirements"],
                preferred_degrees=cdata["preferred_degrees"],
                salary_min=cdata["salary_min"],
                salary_max=cdata["salary_max"],
                salary_currency="USD",
                growth_outlook=cdata["growth_outlook"],
                growth_description=cdata["growth_description"],
                responsibilities=cdata["responsibilities"],
                interest_tags=cdata["interest_tags"],
                trait_profile=cdata["trait_profile"],
                work_environments=cdata["work_environments"],
                demand_score=cdata["demand_score"],
            )
            db.add(career)
            db.flush()
            existing_careers[career.title] = career

        existing_cs = {cs.skill_id for cs in db.query(CareerSkill).filter_by(career_id=career.id).all()}
        for s_name, imp, req_lvl, is_core in cdata["skills"]:
            sk = existing_skills.get(s_name)
            if sk and sk.id not in existing_cs:
                db.add(CareerSkill(
                    career_id=career.id,
                    skill_id=sk.id,
                    importance=imp,
                    required_level=req_lvl,
                    is_core=is_core,
                ))
    db.flush()

    # 4. Assessment Questions
    if db.query(AssessmentQuestion).count() == 0:
        for order, (text, dim, options) in enumerate(ASSESSMENT_QUESTIONS, start=1):
            db.add(AssessmentQuestion(
                question_text=text,
                dimension=dim,
                options_json=options,
                display_order=order,
                is_active=True,
            ))
    db.flush()

    # 5. Courses + CareerCourses
    existing_courses = {c.title: c for c in db.query(Course).all()}
    for (title, platform, desc, diff, dur, url, tags, is_free, rating, c_titles) in COURSES_DATA:
        if title in existing_courses:
            course = existing_courses[title]
        else:
            course = Course(
                title=title,
                platform=platform,
                description=desc,
                difficulty=diff,
                duration=dur,
                url=url,
                skill_tags=tags,
                is_free=is_free,
                rating=rating,
            )
            db.add(course)
            db.flush()
            existing_courses[title] = course

        existing_cc = {cc.career_id for cc in db.query(CareerCourse).filter_by(course_id=course.id).all()}
        for ct in c_titles:
            car = existing_careers.get(ct)
            if car and car.id not in existing_cc:
                db.add(CareerCourse(career_id=car.id, course_id=course.id))
    db.flush()

    # 6. Roadmaps
    for c_title, steps in ROADMAPS_DATA.items():
        career = existing_careers.get(c_title)
        if not career:
            continue
        existing_steps = {r.step_number for r in db.query(Roadmap).filter_by(career_id=career.id).all()}
        for idx, (s_title, s_desc, s_dur, s_phase) in enumerate(steps, start=1):
            if idx not in existing_steps:
                db.add(Roadmap(
                    career_id=career.id,
                    step_number=idx,
                    title=s_title,
                    description=s_desc,
                    estimated_duration=s_dur,
                    phase=s_phase,
                    resources_json=[],
                ))
    db.flush()

    # 7. Default Admin User
    if not db.query(User).filter_by(email="admin@careerpath.ai").first():
        admin = User(
            full_name="Platform Admin",
            email="admin@careerpath.ai",
            password_hash=hash_password("Admin@123"),
            role="admin",
            is_active=True,
        )
        db.add(admin)
        db.flush()
        db.add(StudentProfile(user_id=admin.id, profile_completion=100))

    # 8. Demo Student User (with populated profile so demo dashboard shines)
    demo_student = db.query(User).filter_by(email="student@careerpath.ai").first()
    if not demo_student:
        demo_student = User(
            full_name="Aarav Sharma",
            email="student@careerpath.ai",
            password_hash=hash_password("Student@123"),
            role="student",
            is_active=True,
        )
        db.add(demo_student)
        db.flush()

        profile = StudentProfile(
            user_id=demo_student.id,
            age=21,
            location="Bengaluru, India",
            education_level="Bachelor's Degree",
            degree="B.Tech",
            department="Computer Science & Engineering",
            college_name="National Institute of Technology",
            cgpa=8.7,
            cgpa_scale="10.0",
            favourite_subjects="Machine Learning, Data Structures, Statistics, Databases",
            programming_languages="Python, SQL, JavaScript",
            communication_level=4,
            leadership_level=3,
            problem_solving_level=5,
            analytical_level=5,
            preferred_job_role="Data Scientist",
            expected_salary=95000,
            preferred_work_environment="Hybrid",
            career_goals="Build impactful AI and data science products solving real-world problems.",
            assessment_completed=True,
            assessment_summary={
                "logical_thinking": 88.0,
                "creativity": 64.0,
                "technical_interest": 92.0,
                "communication": 72.0,
                "leadership": 58.0,
                "problem_solving": 90.0,
                "analytical_skills": 94.0,
                "teamwork": 76.0,
            },
            profile_completion=100,
        )
        db.add(profile)

        for s_name, prof in [
            ("Python", 4), ("SQL", 4), ("Pandas & NumPy", 4), ("Statistics", 3),
            ("Machine Learning", 3), ("Data Visualization", 3), ("Git", 3),
            ("Analytical Thinking", 5), ("Problem Solving", 4), ("Communication", 4),
        ]:
            sk = existing_skills.get(s_name)
            if sk:
                db.add(StudentSkill(user_id=demo_student.id, skill_id=sk.id, proficiency=prof))

        for i_name, inten in [("Data & AI", 5), ("Technology", 5), ("Science", 4), ("Research", 4)]:
            it = existing_interests.get(i_name)
            if it:
                db.add(StudentInterest(user_id=demo_student.id, interest_id=it.id, intensity=inten))

        # Populate sample assessment answers for demo student
        questions = db.query(AssessmentQuestion).order_by(AssessmentQuestion.display_order).all()
        for q in questions:
            db.add(AssessmentAnswer(
                user_id=demo_student.id,
                question_id=q.id,
                selected_option="A",
                score_value=4.5,
            ))

        db.commit()

        # Generate initial ML recommendations for demo student
        try:
            from app.services.recommendation_service import run_and_store_recommendations
            run_and_store_recommendations(db, demo_student.id)
        except Exception as e:
            logger.warning("Initial demo recommendations skipped: %s", e)
    else:
        db.commit()

    logger.info(
        "Seed complete: %d skills, %d interests, %d careers, %d questions, %d courses",
        db.query(Skill).count(),
        db.query(Interest).count(),
        db.query(Career).count(),
        db.query(AssessmentQuestion).count(),
        db.query(Course).count(),
    )
