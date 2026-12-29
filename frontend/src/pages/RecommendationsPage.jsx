import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Sparkles, RefreshCw, CheckCircle2, AlertTriangle, GraduationCap,
  TrendingUp, DollarSign, ExternalLink, Map, Target, ArrowRight
} from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api, formatSalary } from '../services/api';
import { useToast } from '../hooks/useToast';

export default function RecommendationsPage() {
  const { success, error } = useToast();
  const [recs, setRecs] = useState([]);
  const [weights, setWeights] = useState({ skills: 35, interests: 25, education: 15, assessment: 15, preferences: 10 });
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);

  const load = async () => {
    try {
      const res = await api.get('/recommendations');
      setRecs(res.recommendations || []);
      if (res.weights) setWeights(res.weights);
    } catch (err) {
      error(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const handleGenerate = async () => {
    setGenerating(true);
    try {
      const res = await api.post('/recommendations/generate', {});
      setRecs(res.recommendations || []);
      success('Top 5 career recommendations generated using weighted ML scoring!');
    } catch (err) {
      error(err.message);
    } finally {
      setGenerating(false);
    }
  };

  if (loading) {
    return (
      <DashboardLayout title="AI Career Recommendations" subtitle="Personalized top 5 matches powered by Scikit-learn">
        <LoadingSpinner label="Fetching your AI recommendations..." />
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout
      title="AI Career Recommendations"
      subtitle="Transparent weighted matching across skills, interests, education, assessment & preferences"
    >
      <div className="space-y-6">
        {/* Controls & Weights Bar */}
        <div className="card p-5 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div className="space-y-2">
            <p className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Active ML Algorithm Weighting (Scikit-learn Cosine Similarity + TF-IDF)
            </p>
            <div className="flex flex-wrap gap-2">
              {Object.entries(weights).map(([k, v]) => (
                <span key={k} className="inline-flex items-center gap-1 rounded-full bg-indigo-50 dark:bg-indigo-500/15 border border-indigo-200/70 dark:border-indigo-500/30 px-3 py-1 text-xs font-semibold text-indigo-700 dark:text-indigo-300 capitalize">
                  {k}: <strong>{v}%</strong>
                </span>
              ))}
            </div>
          </div>
          <button onClick={handleGenerate} disabled={generating} className="btn-primary shrink-0">
            <RefreshCw className={`h-4 w-4 ${generating ? 'animate-spin' : ''}`} />
            {generating ? 'Running ML Engine...' : recs.length ? 'Regenerate Recommendations' : 'Generate Recommendations'}
          </button>
        </div>

        {recs.length === 0 ? (
          <div className="card p-12 text-center space-y-4">
            <div className="mx-auto h-14 w-14 rounded-2xl bg-gradient-to-br from-blue-600 to-purple-600 text-white flex items-center justify-center">
              <Sparkles className="h-7 w-7" />
            </div>
            <h2 className="font-display text-2xl font-bold">Ready to Discover Your Top 5 Careers?</h2>
            <p className="text-sm text-slate-500 dark:text-slate-400 max-w-md mx-auto">
              Our ML engine analyzes your skills, interests, degree, assessment results, and preferences to rank the best-fitting careers for you.
            </p>
            <button onClick={handleGenerate} disabled={generating} className="btn-primary">
              <Sparkles className="h-4 w-4" /> Generate My Top 5 Careers
            </button>
          </div>
        ) : (
          <div className="space-y-6">
            {recs.map((rec) => (
              <div key={rec.career_id} className="card p-6 sm:p-7 hover:shadow-card space-y-5">
                {/* Header */}
                <div className="flex flex-col md:flex-row md:items-start justify-between gap-4">
                  <div className="flex items-start gap-4">
                    <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-gradient-to-br from-blue-600 via-indigo-600 to-purple-600 font-display text-lg font-extrabold text-white shadow-md">
                      #{rec.rank_position}
                    </div>
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <h3 className="font-display text-2xl font-extrabold text-slate-900 dark:text-white">{rec.title}</h3>
                        <span className="badge-gradient">{rec.category}</span>
                      </div>
                      <p className="text-sm text-slate-600 dark:text-slate-300">{rec.short_description}</p>
                    </div>
                  </div>
                  <div className="text-left md:text-right shrink-0">
                    <p className="font-display text-3xl font-extrabold gradient-text">{rec.match_score}%</p>
                    <p className="text-xs font-semibold text-slate-500 dark:text-slate-400">Overall Match</p>
                  </div>
                </div>

                {/* Explanation */}
                <p className="rounded-xl bg-slate-50 dark:bg-slate-800/60 px-4 py-3 text-sm text-slate-700 dark:text-slate-300 border border-slate-100 dark:border-slate-700/60">
                  <Sparkles className="inline h-4 w-4 text-indigo-500 mr-1.5 -mt-0.5" />
                  {rec.explanation}
                </p>

                {/* 5-Factor Score Breakdown */}
                <div className="grid sm:grid-cols-2 lg:grid-cols-5 gap-3">
                  {[
                    { label: 'Skills (35%)', val: rec.breakdown?.skills || 0, color: 'bg-blue-600' },
                    { label: 'Interests (25%)', val: rec.breakdown?.interests || 0, color: 'bg-purple-600' },
                    { label: 'Education (15%)', val: rec.breakdown?.education || 0, color: 'bg-indigo-600' },
                    { label: 'Assessment (15%)', val: rec.breakdown?.assessment || 0, color: 'bg-cyan-500' },
                    { label: 'Preferences (10%)', val: rec.breakdown?.preferences || 0, color: 'bg-emerald-500' },
                  ].map((b) => (
                    <div key={b.label} className="rounded-xl border border-slate-200/70 dark:border-slate-800 p-3 space-y-1.5">
                      <div className="flex justify-between text-[11px] font-semibold text-slate-600 dark:text-slate-400">
                        <span>{b.label}</span>
                        <span className="text-slate-900 dark:text-white">{b.val}%</span>
                      </div>
                      <div className="h-1.5 rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                        <div className={`h-full rounded-full ${b.color}`} style={{ width: `${b.val}%` }} />
                      </div>
                    </div>
                  ))}
                </div>

                {/* Meta Info */}
                <div className="grid sm:grid-cols-3 gap-4 text-sm pt-2">
                  <div className="flex items-start gap-2.5">
                    <DollarSign className="h-4 w-4 text-emerald-500 mt-0.5 shrink-0" />
                    <div>
                      <p className="text-xs font-semibold text-slate-500">Estimated Salary</p>
                      <p className="font-semibold">{formatSalary(rec.salary_min, rec.salary_max)}</p>
                    </div>
                  </div>
                  <div className="flex items-start gap-2.5">
                    <TrendingUp className="h-4 w-4 text-blue-500 mt-0.5 shrink-0" />
                    <div>
                      <p className="text-xs font-semibold text-slate-500">Growth Outlook</p>
                      <p className="font-semibold">{rec.growth_outlook}</p>
                    </div>
                  </div>
                  <div className="flex items-start gap-2.5">
                    <GraduationCap className="h-4 w-4 text-purple-500 mt-0.5 shrink-0" />
                    <div>
                      <p className="text-xs font-semibold text-slate-500">Education Requirements</p>
                      <p className="text-xs text-slate-700 dark:text-slate-300">{rec.education_requirements}</p>
                    </div>
                  </div>
                </div>

                {/* Matched vs Missing Skills */}
                <div className="grid md:grid-cols-2 gap-4 pt-2 border-t border-slate-100 dark:border-slate-800">
                  <div>
                    <p className="text-xs font-semibold uppercase tracking-wide text-emerald-600 dark:text-emerald-400 mb-2 flex items-center gap-1.5">
                      <CheckCircle2 className="h-3.5 w-3.5" /> Matching Skills ({rec.matched_skills?.length || 0})
                    </p>
                    <div className="flex flex-wrap gap-1.5">
                      {(rec.matched_skills || []).length > 0 ? rec.matched_skills.map((s) => (
                        <span key={s.skill} className="rounded-full bg-emerald-50 dark:bg-emerald-500/15 border border-emerald-200 dark:border-emerald-700 px-2.5 py-1 text-xs font-medium text-emerald-700 dark:text-emerald-300">
                          {s.skill} ({s.user_level}/{s.required_level})
                        </span>
                      )) : <span className="text-xs text-slate-400">Add more skills in your profile</span>}
                    </div>
                  </div>
                  <div>
                    <p className="text-xs font-semibold uppercase tracking-wide text-amber-600 dark:text-amber-400 mb-2 flex items-center gap-1.5">
                      <AlertTriangle className="h-3.5 w-3.5" /> Missing Skills ({rec.missing_skills?.length || 0})
                    </p>
                    <div className="flex flex-wrap gap-1.5">
                      {(rec.missing_skills || []).length > 0 ? rec.missing_skills.map((s) => (
                        <span key={s.skill} className="rounded-full bg-amber-50 dark:bg-amber-500/15 border border-amber-200 dark:border-amber-700 px-2.5 py-1 text-xs font-medium text-amber-700 dark:text-amber-300">
                          {s.skill}
                        </span>
                      )) : <span className="text-xs text-emerald-600 font-medium">You cover all required skills!</span>}
                    </div>
                  </div>
                </div>

                {/* Courses */}
                {(rec.recommended_courses || []).length > 0 && (
                  <div className="pt-2 border-t border-slate-100 dark:border-slate-800">
                    <p className="text-xs font-semibold uppercase tracking-wide text-slate-500 mb-2.5">Recommended Courses</p>
                    <div className="flex flex-wrap gap-2">
                      {rec.recommended_courses.map((c) => (
                        <a
                          key={c.id}
                          href={c.url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 dark:border-slate-700 px-3 py-1.5 text-xs font-medium hover:border-indigo-400 hover:text-indigo-600 dark:hover:text-indigo-400 transition"
                        >
                          <span>{c.title}</span>
                          <span className="text-slate-400">({c.platform})</span>
                          <ExternalLink className="h-3 w-3" />
                        </a>
                      ))}
                    </div>
                  </div>
                )}

                {/* Actions */}
                <div className="flex flex-wrap gap-2.5 pt-2">
                  <Link to={`/skill-gap?career=${rec.career_id}`} className="btn-secondary text-xs py-2">
                    <Target className="h-3.5 w-3.5" /> Skill Gap Analysis
                  </Link>
                  <Link to={`/roadmap?career=${rec.career_id}`} className="btn-secondary text-xs py-2">
                    <Map className="h-3.5 w-3.5" /> View 8-Step Roadmap
                  </Link>
                  <Link to={`/careers/${rec.career_id}`} className="btn-primary text-xs py-2">
                    Full Career Details <ArrowRight className="h-3.5 w-3.5" />
                  </Link>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </DashboardLayout>
  );
}
