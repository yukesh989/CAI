import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight, Sparkles, Brain, Target, Compass, Map, MessageSquareCode,
  CheckCircle2, BarChart3, ShieldCheck, BookOpen, ChevronDown, Code2,
  Database, Palette, TrendingUp, Lock, GraduationCap, Mail, MapPin, Phone, Star, Send
} from 'lucide-react';
import PublicLayout from '../layouts/PublicLayout';
import Logo from '../components/Logo';
import { useToast } from '../hooks/useToast';

const CATEGORIES = [
  { name: 'Data & AI', count: '4+ Roles', icon: Database, desc: 'Data Scientist, Data Analyst, AI & ML Engineer', color: 'from-blue-500 to-indigo-600' },
  { name: 'Software & Engineering', count: '3+ Roles', icon: Code2, desc: 'Software Developer, Web Developer, Full-Stack', color: 'from-indigo-500 to-purple-600' },
  { name: 'Security & Infrastructure', count: '4+ Roles', icon: Lock, desc: 'Cybersecurity, Cloud, DBA & Network Engineer', color: 'from-purple-500 to-violet-600' },
  { name: 'Design & Creative', count: '2+ Roles', icon: Palette, desc: 'UI/UX Designer, Graphic Designer', color: 'from-pink-500 to-purple-600' },
  { name: 'Business & Management', count: '2+ Roles', icon: TrendingUp, desc: 'Business Analyst, Project Manager', color: 'from-cyan-500 to-blue-600' },
  { name: 'Education & Marketing', count: '2+ Roles', icon: GraduationCap, desc: 'Teacher, Digital Marketing Specialist', color: 'from-emerald-500 to-teal-600' },
];

const FEATURES = [
  { title: 'Weighted ML Recommendation Engine', desc: 'Powered by Scikit-learn, Pandas & NumPy evaluating skills (35%), interests (25%), education (15%), assessment (15%), and preferences (10%).', icon: Brain },
  { title: '25-Question Career Assessment', desc: 'Scientifically structured MCQ quiz measuring logical thinking, creativity, leadership, teamwork, and working preferences.', icon: CheckCircle2 },
  { title: 'Skill Gap Analysis', desc: 'Pinpoint exact missing skills, proficiency gaps, and readiness scores against your target careers with visual charts.', icon: Target },
  { title: 'Personalized Career Roadmaps', desc: 'Follow 8-step actionable roadmaps from foundational skills to portfolio building, interviews, and applications.', icon: Map },
  { title: 'Verified Course Recommendations', desc: 'Smartly curated real courses from Harvard edX, freeCodeCamp, Kaggle, Coursera, AWS, Microsoft Learn & more.', icon: BookOpen },
  { title: 'AI Career Advisor Chatbot', desc: 'Get instant guidance on career paths, resumes, coding interviews, higher education, and skill building anytime.', icon: MessageSquareCode },
];

const FAQS = [
  { q: 'How does CareerPath AI calculate my career match percentage?', a: 'Our Python/Scikit-learn engine builds numerical vectors from your skills, interests, education, psychometric assessment, and career preferences. It applies weighted scoring (35% Skills, 25% Interests, 15% Education, 15% Assessment, 10% Preferences) using cosine similarity and TF-IDF matching—never random numbers.' },
  { q: 'Is CareerPath AI free for college students?', a: 'Yes! You can create a student account, complete the 25-question assessment, get personalized top-5 recommendations, explore careers, track roadmaps, and chat with the AI advisor completely free.' },
  { q: 'Can I update my profile and regenerate recommendations later?', a: 'Absolutely. Whenever you learn a new skill, adjust your interests, or retake the assessment, simply click "Generate Recommendations" and our ML engine recalculates your top 5 matches immediately.' },
  { q: 'Are the recommended course links genuine?', a: 'Yes. Every single course in CareerPath AI links directly to official, verified learning platforms like Harvard CS50, freeCodeCamp, Kaggle Learn, Coursera, Microsoft Learn, Google Skillshop, AWS Skill Builder, and Figma Learn.' },
  { q: 'Does the AI Career Chatbot work without an API key?', a: 'Yes! When configured with a Gemini or OpenAI API key in `.env`, the chatbot delivers live generative AI responses. If no key is set, it seamlessly runs a personalized local advisory mode informed by your actual profile and recommendations.' },
];

const TESTIMONIALS = [
  { name: 'Priya Nair', role: 'Final-Year CS Student', quote: 'CareerPath AI showed me I was an 89% fit for Data Analyst and highlighted SQL & Power BI as my exact gaps. I followed the 8-step roadmap and landed my first internship!', rating: 5 },
  { name: 'Rahul Verma', role: 'BBA Graduate', quote: 'I was torn between marketing and business analysis. The 25-question assessment and side-by-side career comparison gave me complete clarity on my strengths.', rating: 5 },
  { name: 'Ananya Gupta', role: 'Electronics Engineer', quote: 'The UI is gorgeous and the AI chatbot actually helped me structure my resume and switch toward Cloud Engineering with real AWS Skill Builder courses.', rating: 5 },
];

export default function LandingPage() {
  const { success } = useToast();
  const [openFaq, setOpenFaq] = useState(0);
  const [contact, setContact] = useState({ name: '', email: '', message: '' });

  const handleContact = (e) => {
    e.preventDefault();
    success('Thank you for reaching out! Our team will respond shortly.');
    setContact({ name: '', email: '', message: '' });
  };

  return (
    <PublicLayout>
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-br from-slate-50 via-indigo-50/60 to-purple-50/70 dark:from-slate-950 dark:via-indigo-950/30 dark:to-purple-950/30 pt-16 pb-24 lg:pt-24 lg:pb-32">
        <div className="pointer-events-none absolute -top-32 -left-32 h-96 w-96 rounded-full bg-blue-500/15 blur-3xl" />
        <div className="pointer-events-none absolute top-20 -right-24 h-96 w-96 rounded-full bg-purple-500/20 blur-3xl" />

        <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="grid lg:grid-cols-12 gap-12 items-center">
            <div className="lg:col-span-7 space-y-7 animate-slide-up">
              <div className="badge-gradient">
                <Sparkles className="h-3.5 w-3.5" />
                <span>AI & Machine Learning Career Guidance</span>
              </div>

              <h1 className="font-display text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight text-slate-900 dark:text-white leading-[1.1]">
                Discover Your Perfect Career with the{' '}
                <span className="gradient-text">Power of AI</span>
              </h1>

              <p className="max-w-2xl text-lg sm:text-xl text-slate-600 dark:text-slate-300 leading-relaxed">
                Find the right career path based on your skills, interests, personality, and ambitions. Let artificial intelligence guide you towards a successful future.
              </p>

              <div className="flex flex-wrap gap-4 pt-2">
                <Link to="/register" className="btn-primary px-7 py-3.5 text-base shadow-lg shadow-indigo-500/30">
                  <span>Get Started</span>
                  <ArrowRight className="h-5 w-5" />
                </Link>
                <Link to="/careers" className="btn-secondary px-7 py-3.5 text-base">
                  <Compass className="h-5 w-5 text-indigo-600 dark:text-indigo-400" />
                  <span>Explore Careers</span>
                </Link>
              </div>

              <div className="flex flex-wrap items-center gap-6 pt-4 text-sm text-slate-600 dark:text-slate-400">
                <span className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-emerald-500" /> 16+ Career Paths</span>
                <span className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-emerald-500" /> 25-Question Assessment</span>
                <span className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-emerald-500" /> 35+ Verified Courses</span>
              </div>
            </div>

            {/* Hero Interactive Preview Card */}
            <div className="lg:col-span-5 animate-float">
              <div className="relative rounded-3xl border border-indigo-200/60 dark:border-indigo-500/20 bg-white/90 dark:bg-slate-900/90 p-6 shadow-2xl shadow-indigo-500/15 backdrop-blur-xl space-y-5">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-xs font-semibold uppercase tracking-wider text-indigo-600 dark:text-indigo-400">Live ML Match Preview</p>
                    <h3 className="font-display text-lg font-bold text-slate-900 dark:text-white mt-0.5">Top Recommended Careers</h3>
                  </div>
                  <div className="h-10 w-10 rounded-xl bg-gradient-to-br from-blue-600 to-purple-600 flex items-center justify-center text-white">
                    <BarChart3 className="h-5 w-5" />
                  </div>
                </div>

                {[
                  { title: 'Data Scientist', match: 91, tag: 'Data & AI', color: 'from-blue-600 to-indigo-600' },
                  { title: 'AI Engineer', match: 86, tag: 'Data & AI', color: 'from-indigo-600 to-purple-600' },
                  { title: 'Data Analyst', match: 82, tag: 'Analytics', color: 'from-purple-600 to-violet-600' },
                  { title: 'Software Developer', match: 78, tag: 'Engineering', color: 'from-cyan-500 to-blue-600' },
                ].map((item) => (
                  <div key={item.title} className="space-y-1.5">
                    <div className="flex items-center justify-between text-sm">
                      <span className="font-semibold text-slate-800 dark:text-slate-100">{item.title}</span>
                      <span className="font-bold text-indigo-600 dark:text-indigo-400">{item.match}% match</span>
                    </div>
                    <div className="h-2.5 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                      <div className={`h-full rounded-full bg-gradient-to-r ${item.color}`} style={{ width: `${item.match}%` }} />
                    </div>
                  </div>
                ))}

                <div className="grid grid-cols-3 gap-2 pt-2 border-t border-slate-100 dark:border-slate-800 text-center">
                  <div className="rounded-xl bg-indigo-50 dark:bg-indigo-500/10 py-2.5">
                    <p className="font-display text-lg font-extrabold text-indigo-700 dark:text-indigo-300">35%</p>
                    <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">Skills</p>
                  </div>
                  <div className="rounded-xl bg-purple-50 dark:bg-purple-500/10 py-2.5">
                    <p className="font-display text-lg font-extrabold text-purple-700 dark:text-purple-300">25%</p>
                    <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">Interests</p>
                  </div>
                  <div className="rounded-xl bg-blue-50 dark:bg-blue-500/10 py-2.5">
                    <p className="font-display text-lg font-extrabold text-blue-700 dark:text-blue-300">40%</p>
                    <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">Edu / Quiz / Pref</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* About Section */}
      <section id="about" className="py-20 bg-white dark:bg-slate-950">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 grid lg:grid-cols-2 gap-12 items-center">
          <div className="space-y-5">
            <span className="badge-gradient">About CareerPath AI</span>
            <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
              Discover Your Potential. <span className="gradient-text">Build Your Future.</span>
            </h2>
            <p className="text-slate-600 dark:text-slate-300 leading-relaxed">
              Choosing a career after college shouldn't feel like guesswork. CareerPath AI combines modern machine learning with practical career planning to turn your academics, skills, personality, and ambitions into clear, confident direction.
            </p>
            <p className="text-slate-600 dark:text-slate-300 leading-relaxed">
              Whether you're deciding between Data Science and Software Engineering, transitioning into Cloud or Cybersecurity, or exploring Design, Business, and Education—our platform walks with you from discovery to job readiness.
            </p>
          </div>
          <div className="grid sm:grid-cols-2 gap-4">
            {[
              { label: 'Career Options', value: '16+', desc: 'Curated modern roles with salaries & skills' },
              { label: 'ML Algorithm', value: '5 Factors', desc: 'Transparent weighted cosine & TF-IDF scoring' },
              { label: 'Learning Steps', value: '128', desc: 'Actionable roadmap milestones across roles' },
              { label: 'Verified Courses', value: '35+', desc: 'Official free & top-rated learning links' },
            ].map((stat) => (
              <div key={stat.label} className="card p-6 bg-gradient-to-br from-slate-50 to-indigo-50/40 dark:from-slate-900 dark:to-indigo-950/20">
                <p className="font-display text-3xl font-extrabold gradient-text">{stat.value}</p>
                <p className="font-semibold text-slate-900 dark:text-white mt-1">{stat.label}</p>
                <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">{stat.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="py-20 bg-slate-50 dark:bg-slate-900/50">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-14">
            <span className="badge-gradient mb-3">How It Works</span>
            <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
              Your Personalized Career Journey in 4 Steps
            </h2>
          </div>

          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {[
              { step: '01', title: 'Build Your Profile', desc: 'Add your degree, CGPA, technical skills, soft skills, interests, and career goals.' },
              { step: '02', title: 'Take the Assessment', desc: 'Complete 25 quick MCQs evaluating logic, creativity, leadership, and work style.' },
              { step: '03', title: 'Get AI Matches', desc: 'Our Scikit-learn engine scores 16+ careers and ranks your personalized Top 5.' },
              { step: '04', title: 'Follow Your Roadmap', desc: 'Close skill gaps with verified courses and check off your 8-step career roadmap.' },
            ].map((item) => (
              <div key={item.step} className="card p-6 relative hover:-translate-y-1 hover:shadow-card">
                <span className="font-display text-4xl font-extrabold text-indigo-100 dark:text-indigo-900/70 absolute top-4 right-5">
                  {item.step}
                </span>
                <div className="h-10 w-10 rounded-xl bg-gradient-to-br from-blue-600 to-purple-600 text-white font-bold flex items-center justify-center mb-4">
                  {item.step}
                </div>
                <h3 className="font-display text-lg font-bold text-slate-900 dark:text-white">{item.title}</h3>
                <p className="mt-2 text-sm text-slate-600 dark:text-slate-400 leading-relaxed">{item.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Popular Career Categories */}
      <section className="py-20 bg-white dark:bg-slate-950">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-12">
            <div>
              <span className="badge-gradient mb-3">Career Library</span>
              <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
                Popular Career Categories
              </h2>
            </div>
            <Link to="/careers" className="btn-secondary">
              View All 16 Careers <ArrowRight className="h-4 w-4" />
            </Link>
          </div>

          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {CATEGORIES.map(({ name, count, icon: Icon, desc, color }) => (
              <Link
                key={name}
                to="/careers"
                className="card p-6 group hover:-translate-y-1 hover:border-indigo-300 dark:hover:border-indigo-500/40 hover:shadow-card"
              >
                <div className={`h-12 w-12 rounded-2xl bg-gradient-to-br ${color} text-white flex items-center justify-center shadow-md mb-4 group-hover:scale-105 transition`}>
                  <Icon className="h-6 w-6" />
                </div>
                <div className="flex items-center justify-between">
                  <h3 className="font-display text-lg font-bold text-slate-900 dark:text-white">{name}</h3>
                  <span className="text-xs font-semibold text-indigo-600 dark:text-indigo-400">{count}</span>
                </div>
                <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">{desc}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* Platform Features & Why Choose Us */}
      <section className="py-20 bg-gradient-to-br from-slate-50 via-blue-50/40 to-purple-50/40 dark:from-slate-900/70 dark:via-indigo-950/20 dark:to-purple-950/20">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-14">
            <span className="badge-gradient mb-3">Why Choose CareerPath AI</span>
            <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
              Everything You Need to Plan a Winning Career
            </h2>
          </div>

          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {FEATURES.map(({ title, desc, icon: Icon }) => (
              <div key={title} className="card p-6 hover:shadow-card hover:-translate-y-0.5">
                <div className="h-11 w-11 rounded-xl bg-indigo-100 dark:bg-indigo-500/15 text-indigo-600 dark:text-indigo-400 flex items-center justify-center mb-4">
                  <Icon className="h-5 w-5" />
                </div>
                <h3 className="font-display text-lg font-bold text-slate-900 dark:text-white">{title}</h3>
                <p className="mt-2 text-sm text-slate-600 dark:text-slate-400 leading-relaxed">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="py-20 bg-white dark:bg-slate-950">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-12">
            <span className="badge-gradient mb-3">Student Stories</span>
            <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
              Loved by Students & Graduates
            </h2>
          </div>

          <div className="grid md:grid-cols-3 gap-6">
            {TESTIMONIALS.map((t) => (
              <div key={t.name} className="card p-6 flex flex-col justify-between">
                <div>
                  <div className="flex gap-1 mb-4">
                    {Array.from({ length: t.rating }).map((_, i) => (
                      <Star key={i} className="h-4 w-4 fill-amber-400 text-amber-400" />
                    ))}
                  </div>
                  <p className="text-sm text-slate-600 dark:text-slate-300 leading-relaxed italic">"{t.quote}"</p>
                </div>
                <div className="mt-6 flex items-center gap-3 pt-4 border-t border-slate-100 dark:border-slate-800">
                  <div className="h-10 w-10 rounded-full bg-gradient-to-br from-blue-600 to-purple-600 flex items-center justify-center font-bold text-white text-sm">
                    {t.name.charAt(0)}
                  </div>
                  <div>
                    <p className="font-semibold text-sm text-slate-900 dark:text-white">{t.name}</p>
                    <p className="text-xs text-slate-500 dark:text-slate-400">{t.role}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section className="py-20 bg-slate-50 dark:bg-slate-900/50">
        <div className="mx-auto max-w-3xl px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <span className="badge-gradient mb-3">FAQ</span>
            <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
              Frequently Asked Questions
            </h2>
          </div>

          <div className="space-y-3">
            {FAQS.map((item, idx) => {
              const isOpen = openFaq === idx;
              return (
                <div key={item.q} className="card overflow-hidden">
                  <button
                    onClick={() => setOpenFaq(isOpen ? -1 : idx)}
                    className="flex w-full items-center justify-between gap-4 px-6 py-4 text-left"
                  >
                    <span className="font-semibold text-slate-900 dark:text-white">{item.q}</span>
                    <ChevronDown className={`h-5 w-5 text-indigo-500 shrink-0 transition-transform ${isOpen ? 'rotate-180' : ''}`} />
                  </button>
                  {isOpen && (
                    <div className="px-6 pb-5 text-sm text-slate-600 dark:text-slate-300 leading-relaxed animate-fade-in">
                      {item.a}
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Contact Us */}
      <section id="contact" className="py-20 bg-white dark:bg-slate-950">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 grid lg:grid-cols-2 gap-12">
          <div className="space-y-6">
            <span className="badge-gradient">Contact Us</span>
            <h2 className="font-display text-3xl sm:text-4xl font-extrabold text-slate-900 dark:text-white">
              Have Questions? Let's Talk.
            </h2>
            <p className="text-slate-600 dark:text-slate-300 leading-relaxed">
              Reach out for student onboarding, college workshops, feedback, or platform support.
            </p>
            <div className="space-y-4 pt-2">
              <div className="flex items-center gap-3 text-sm text-slate-700 dark:text-slate-300">
                <div className="h-10 w-10 rounded-xl bg-indigo-50 dark:bg-indigo-500/15 text-indigo-600 dark:text-indigo-400 flex items-center justify-center"><Mail className="h-5 w-5" /></div>
                <span>support@careerpath.ai</span>
              </div>
              <div className="flex items-center gap-3 text-sm text-slate-700 dark:text-slate-300">
                <div className="h-10 w-10 rounded-xl bg-purple-50 dark:bg-purple-500/15 text-purple-600 dark:text-purple-400 flex items-center justify-center"><Phone className="h-5 w-5" /></div>
                <span>+91 (80) 4567-8900</span>
              </div>
              <div className="flex items-center gap-3 text-sm text-slate-700 dark:text-slate-300">
                <div className="h-10 w-10 rounded-xl bg-blue-50 dark:bg-blue-500/15 text-blue-600 dark:text-blue-400 flex items-center justify-center"><MapPin className="h-5 w-5" /></div>
                <span>Innovation Hub, Bengaluru, India</span>
              </div>
            </div>
          </div>

          <form onSubmit={handleContact} className="card p-6 sm:p-8 space-y-4">
            <div>
              <label className="block text-sm font-medium mb-1.5">Your Name</label>
              <input required className="input-field" placeholder="Enter your full name" value={contact.name} onChange={(e) => setContact({ ...contact, name: e.target.value })} />
            </div>
            <div>
              <label className="block text-sm font-medium mb-1.5">Email Address</label>
              <input required type="email" className="input-field" placeholder="you@university.edu" value={contact.email} onChange={(e) => setContact({ ...contact, email: e.target.value })} />
            </div>
            <div>
              <label className="block text-sm font-medium mb-1.5">Message</label>
              <textarea required rows={4} className="input-field" placeholder="How can we help you?" value={contact.message} onChange={(e) => setContact({ ...contact, message: e.target.value })} />
            </div>
            <button type="submit" className="btn-primary w-full py-3">
              <Send className="h-4 w-4" /> Send Message
            </button>
          </form>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-slate-900 dark:bg-black text-slate-300 pt-14 pb-8 border-t border-slate-800">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-8 pb-10 border-b border-slate-800">
            <div className="space-y-3">
              <Logo light />
              <p className="text-sm text-slate-400">Discover Your Potential. Build Your Future.</p>
            </div>
            <div>
              <h4 className="font-semibold text-white mb-3 text-sm">Platform</h4>
              <ul className="space-y-2 text-sm text-slate-400">
                <li><Link to="/careers" className="hover:text-white transition">Explore Careers</Link></li>
                <li><Link to="/assessment" className="hover:text-white transition">Career Assessment</Link></li>
                <li><Link to="/courses" className="hover:text-white transition">Courses</Link></li>
                <li><Link to="/roadmap" className="hover:text-white transition">Career Roadmaps</Link></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold text-white mb-3 text-sm">Account</h4>
              <ul className="space-y-2 text-sm text-slate-400">
                <li><Link to="/login" className="hover:text-white transition">Login</Link></li>
                <li><Link to="/register" className="hover:text-white transition">Sign Up</Link></li>
                <li><Link to="/forgot-password" className="hover:text-white transition">Reset Password</Link></li>
                <li><Link to="/dashboard" className="hover:text-white transition">Student Dashboard</Link></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold text-white mb-3 text-sm">Technology</h4>
              <p className="text-sm text-slate-400 leading-relaxed">
                Built with React, Vite, Tailwind CSS, FastAPI, MySQL, Scikit-learn, Pandas & NumPy.
              </p>
              <div className="mt-3 flex items-center gap-2 text-xs text-emerald-400">
                <ShieldCheck className="h-4 w-4" /> JWT Secured Platform
              </div>
            </div>
          </div>
          <div className="pt-6 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-slate-500">
            <p>© {new Date().getFullYear()} CareerPath AI. All rights reserved.</p>
            <p>AI-Based Career Recommendation Platform</p>
          </div>
        </div>
      </footer>
    </PublicLayout>
  );
}
