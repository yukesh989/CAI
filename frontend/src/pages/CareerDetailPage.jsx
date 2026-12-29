import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import {
  ArrowLeft, Bookmark, BookmarkCheck, DollarSign, TrendingUp,
  GraduationCap, CheckCircle2, Map, Target, ExternalLink, Briefcase
} from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import PublicLayout from '../layouts/PublicLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api, formatSalary } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../hooks/useToast';

export default function CareerDetailPage() {
  const { id } = useParams();
  const { isAuthenticated } = useAuth();
  const { success, error } = useToast();
  const [career, setCareer] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      try {
        const data = await api.get(`/careers/${id}`);
        setCareer(data);
      } catch (err) {
        error(err.message);
      } finally {
        setLoading(false);
      }
    })();
  }, [id]);

  const toggleSave = async () => {
    if (!isAuthenticated) {
      error('Please log in to bookmark careers.');
      return;
    }
    try {
      const res = await api.post(`/student/saved-careers/${career.id}`, {});
      setCareer((p) => ({ ...p, is_saved: res.saved }));
      success(res.message);
    } catch (err) {
      error(err.message);
    }
  };

  const body = loading ? (
    <LoadingSpinner label="Loading career details..." />
  ) : !career ? (
    <div className="card p-10 text-center">Career not found.</div>
  ) : (
    <div className={`${isAuthenticated ? '' : 'mx-auto max-w-5xl px-4 py-10'} space-y-6`}>
      <Link to="/careers" className="inline-flex items-center gap-1.5 text-sm font-medium text-indigo-600 dark:text-indigo-400 hover:underline">
        <ArrowLeft className="h-4 w-4" /> Back to Explore Careers
      </Link>

      {/* Hero Header */}
      <div className="rounded-3xl bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-700 p-6 sm:p-8 text-white shadow-xl">
        <div className="flex flex-col md:flex-row md:items-start justify-between gap-4">
          <div className="space-y-2 max-w-2xl">
            <span className="inline-flex rounded-full bg-white/20 px-3 py-1 text-xs font-semibold">{career.category}</span>
            <h1 className="font-display text-3xl sm:text-4xl font-extrabold">{career.title}</h1>
            <p className="text-indigo-100 leading-relaxed">{career.description}</p>
          </div>
          <button
            onClick={toggleSave}
            className="inline-flex items-center gap-2 rounded-xl bg-white/15 border border-white/25 px-4 py-2.5 text-sm font-semibold hover:bg-white/25 transition shrink-0"
          >
            {career.is_saved ? <BookmarkCheck className="h-4 w-4" /> : <Bookmark className="h-4 w-4" />}
            {career.is_saved ? 'Saved' : 'Save Career'}
          </button>
        </div>

        <div className="grid sm:grid-cols-3 gap-4 mt-6 pt-6 border-t border-white/20 text-sm">
          <div className="flex items-center gap-2.5">
            <DollarSign className="h-5 w-5 text-emerald-300" />
            <div><p className="text-xs text-indigo-200">Estimated Salary</p><p className="font-bold">{formatSalary(career.salary_min, career.salary_max)}</p></div>
          </div>
          <div className="flex items-center gap-2.5">
            <TrendingUp className="h-5 w-5 text-cyan-300" />
            <div><p className="text-xs text-indigo-200">Growth Outlook</p><p className="font-bold">{career.growth_outlook}</p></div>
          </div>
          <div className="flex items-center gap-2.5">
            <Briefcase className="h-5 w-5 text-purple-200" />
            <div><p className="text-xs text-indigo-200">Work Style</p><p className="font-bold">{(career.work_environments || []).join(' • ')}</p></div>
          </div>
        </div>
      </div>

      {/* Action CTAs */}
      {isAuthenticated && (
        <div className="flex flex-wrap gap-3">
          <Link to={`/skill-gap?career=${career.id}`} className="btn-primary">
            <Target className="h-4 w-4" /> Analyze My Skill Gap
          </Link>
          <Link to={`/roadmap?career=${career.id}`} className="btn-secondary">
            <Map className="h-4 w-4" /> Open 8-Step Career Roadmap
          </Link>
        </div>
      )}

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card p-6 space-y-4">
          <h2 className="font-display text-lg font-bold">Key Responsibilities</h2>
          <ul className="space-y-2.5">
            {(career.responsibilities || []).map((r) => (
              <li key={r} className="flex items-start gap-2.5 text-sm text-slate-700 dark:text-slate-300">
                <CheckCircle2 className="h-4 w-4 text-emerald-500 mt-0.5 shrink-0" />
                <span>{r}</span>
              </li>
            ))}
          </ul>
        </div>

        <div className="card p-6 space-y-4">
          <h2 className="font-display text-lg font-bold flex items-center gap-2">
            <GraduationCap className="h-5 w-5 text-indigo-600" /> Education & Growth
          </h2>
          <div>
            <p className="text-xs font-semibold uppercase text-slate-500 mb-1">Educational Requirements</p>
            <p className="text-sm text-slate-700 dark:text-slate-300">{career.education_requirements}</p>
          </div>
          <div>
            <p className="text-xs font-semibold uppercase text-slate-500 mb-1">Career Growth Opportunities</p>
            <p className="text-sm text-slate-700 dark:text-slate-300">{career.growth_description}</p>
          </div>
          <div className="flex flex-wrap gap-1.5 pt-1">
            {(career.preferred_degrees || []).map((d) => (
              <span key={d} className="rounded-full bg-indigo-50 dark:bg-indigo-500/15 px-2.5 py-1 text-xs font-medium text-indigo-700 dark:text-indigo-300">{d}</span>
            ))}
          </div>
        </div>
      </div>

      {/* Required Skills */}
      <div className="card p-6 space-y-4">
        <h2 className="font-display text-lg font-bold">Required Skills & Importance</h2>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {(career.required_skills || []).map((s) => (
            <div key={s.name} className="rounded-xl border border-slate-200/80 dark:border-slate-800 p-3.5 space-y-1.5">
              <div className="flex items-center justify-between">
                <span className="font-semibold text-sm">{s.name}</span>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${s.is_core ? 'bg-indigo-100 text-indigo-700 dark:bg-indigo-500/20 dark:text-indigo-300' : 'bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-400'}`}>
                  {s.is_core ? 'Core' : 'Bonus'}
                </span>
              </div>
              <div className="flex items-center justify-between text-xs text-slate-500">
                <span>Target level: {s.required_level}/5</span>
                <span>Weight: {Math.round(s.importance * 100)}%</span>
              </div>
              <div className="h-1.5 rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                <div className="h-full bg-gradient-to-r from-blue-600 to-purple-600" style={{ width: `${(s.required_level / 5) * 100}%` }} />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Recommended Courses */}
      {(career.courses || []).length > 0 && (
        <div className="card p-6 space-y-4">
          <h2 className="font-display text-lg font-bold">Recommended Courses for {career.title}</h2>
          <div className="grid md:grid-cols-2 gap-4">
            {career.courses.map((c) => (
              <a
                key={c.id}
                href={c.url}
                target="_blank"
                rel="noopener noreferrer"
                className="group rounded-xl border border-slate-200 dark:border-slate-800 p-4 hover:border-indigo-400 hover:shadow-md transition space-y-2"
              >
                <div className="flex items-center justify-between">
                  <span className="badge-gradient text-[11px]">{c.platform}</span>
                  <ExternalLink className="h-4 w-4 text-slate-400 group-hover:text-indigo-600" />
                </div>
                <h3 className="font-semibold text-sm">{c.title}</h3>
                <p className="text-xs text-slate-500 dark:text-slate-400 line-clamp-2">{c.description}</p>
                <div className="flex gap-3 text-xs text-slate-500">
                  <span>{c.difficulty}</span>•<span>{c.duration}</span>{c.is_free && <span className="text-emerald-600 font-semibold">• Free</span>}
                </div>
              </a>
            ))}
          </div>
        </div>
      )}
    </div>
  );

  return isAuthenticated ? (
    <DashboardLayout title={career?.title || 'Career Details'} subtitle="Comprehensive career profile & requirements">
      {body}
    </DashboardLayout>
  ) : (
    <PublicLayout>{body}</PublicLayout>
  );
}
