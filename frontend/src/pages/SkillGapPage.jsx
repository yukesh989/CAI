import React, { useEffect, useState } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, Legend
} from 'recharts';
import { CheckCircle2, AlertTriangle, TrendingUp, ExternalLink, Map } from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';

export default function SkillGapPage() {
  const [params, setParams] = useSearchParams();
  const { error } = useToast();

  const [careers, setCareers] = useState([]);
  const [selectedCareerId, setSelectedCareerId] = useState(params.get('career') || '');
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      try {
        const [carRes, recRes] = await Promise.all([
          api.get('/careers'),
          api.get('/recommendations'),
        ]);
        const list = carRes.careers || [];
        setCareers(list);
        const initial =
          params.get('career') ||
          recRes.recommendations?.[0]?.career_id ||
          list[0]?.id;
        if (initial) setSelectedCareerId(String(initial));
      } catch (err) {
        error(err.message);
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  useEffect(() => {
    if (!selectedCareerId) return;
    setParams({ career: selectedCareerId }, { replace: true });
    (async () => {
      try {
        const res = await api.get(`/recommendations/skill-gap/${selectedCareerId}`);
        setReport(res);
      } catch (err) {
        error(err.message);
      }
    })();
  }, [selectedCareerId]);

  if (loading) {
    return (
      <DashboardLayout title="Skill Gap Analysis" subtitle="Compare your current skills against target career requirements">
        <LoadingSpinner label="Analyzing skill gaps..." />
      </DashboardLayout>
    );
  }

  const allItems = [
    ...(report?.existing_skills || []),
    ...(report?.skills_to_improve || []),
    ...(report?.missing_skills || []),
  ];
  const chartData = allItems.map((s) => ({
    name: s.skill.length > 14 ? s.skill.slice(0, 14) + '…' : s.skill,
    full: s.skill,
    'Your Level': s.user_level,
    'Required Level': s.required_level,
  }));

  return (
    <DashboardLayout
      title="Skill Gap Analysis"
      subtitle="See what you already have, what to improve, and what to learn next"
    >
      <div className="space-y-6">
        {/* Career Selector */}
        <div className="card p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="flex-1 max-w-md">
            <label className="block text-xs font-semibold uppercase text-slate-500 mb-1.5">Target Career</label>
            <select
              className="input-field"
              value={selectedCareerId}
              onChange={(e) => setSelectedCareerId(e.target.value)}
            >
              {careers.map((c) => (
                <option key={c.id} value={c.id}>{c.title} ({c.category})</option>
              ))}
            </select>
          </div>

          {report && (
            <div className="flex items-center gap-6">
              <div className="text-right">
                <p className="text-xs font-semibold uppercase text-slate-500">Skill Readiness</p>
                <p className="font-display text-3xl font-extrabold gradient-text">{report.readiness_score}%</p>
              </div>
              <Link to={`/roadmap?career=${report.career_id}`} className="btn-primary text-xs">
                <Map className="h-4 w-4" /> Open Roadmap
              </Link>
            </div>
          )}
        </div>

        {report && (
          <>
            {/* Summary buckets */}
            <div className="grid md:grid-cols-3 gap-4">
              <div className="card p-5 border-l-4 border-l-emerald-500">
                <p className="text-xs font-semibold uppercase text-emerald-600 flex items-center gap-1.5">
                  <CheckCircle2 className="h-4 w-4" /> Strong / Existing Skills
                </p>
                <p className="font-display text-3xl font-extrabold mt-2">{report.existing_skills.length}</p>
                <p className="text-xs text-slate-500 mt-1">Meet or exceed required level</p>
              </div>
              <div className="card p-5 border-l-4 border-l-amber-500">
                <p className="text-xs font-semibold uppercase text-amber-600 flex items-center gap-1.5">
                  <TrendingUp className="h-4 w-4" /> Skills to Improve
                </p>
                <p className="font-display text-3xl font-extrabold mt-2">{report.skills_to_improve.length}</p>
                <p className="text-xs text-slate-500 mt-1">Level up proficiency to match target</p>
              </div>
              <div className="card p-5 border-l-4 border-l-rose-500">
                <p className="text-xs font-semibold uppercase text-rose-600 flex items-center gap-1.5">
                  <AlertTriangle className="h-4 w-4" /> Missing Skills
                </p>
                <p className="font-display text-3xl font-extrabold mt-2">{report.missing_skills.length}</p>
                <p className="text-xs text-slate-500 mt-1">Priority skills to learn next</p>
              </div>
            </div>

            {/* Chart */}
            <div className="card p-6">
              <h3 className="font-display text-lg font-bold mb-1">Your Proficiency vs. Required Level</h3>
              <p className="text-xs text-slate-500 dark:text-slate-400 mb-5">Scale: 0 (Missing) to 5 (Expert)</p>
              <div className="h-80">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={chartData} margin={{ bottom: 30, left: -12 }}>
                    <CartesianGrid strokeDasharray="3 3" strokeOpacity={0.15} />
                    <XAxis dataKey="name" tick={{ fill: '#64748b', fontSize: 11 }} angle={-20} textAnchor="end" interval={0} />
                    <YAxis domain={[0, 5]} ticks={[0, 1, 2, 3, 4, 5]} tick={{ fill: '#64748b', fontSize: 11 }} />
                    <Tooltip labelFormatter={(_, p) => p?.[0]?.payload?.full || ''} contentStyle={{ borderRadius: 12, border: 'none', boxShadow: '0 10px 25px rgba(0,0,0,0.12)' }} />
                    <Legend wrapperStyle={{ paddingTop: 18 }} />
                    <Bar dataKey="Your Level" fill="#6366f1" radius={[6, 6, 0, 0]} />
                    <Bar dataKey="Required Level" fill="#c7d2fe" radius={[6, 6, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Detailed Lists */}
            <div className="grid lg:grid-cols-3 gap-5">
              {[
                { title: 'Existing Skills', items: report.existing_skills, empty: 'Add skills in your profile to see strengths.', bar: 'bg-emerald-500', pill: 'bg-emerald-50 dark:bg-emerald-500/15 text-emerald-700 dark:text-emerald-300' },
                { title: 'Skills to Improve', items: report.skills_to_improve, empty: 'No partial gaps—great job!', bar: 'bg-amber-500', pill: 'bg-amber-50 dark:bg-amber-500/15 text-amber-700 dark:text-amber-300' },
                { title: 'Missing Skills', items: report.missing_skills, empty: 'Awesome! You cover every required skill.', bar: 'bg-rose-500', pill: 'bg-rose-50 dark:bg-rose-500/15 text-rose-700 dark:text-rose-300' },
              ].map((col) => (
                <div key={col.title} className="card p-5 space-y-3">
                  <h3 className="font-display font-bold">{col.title}</h3>
                  {col.items.length === 0 ? (
                    <p className="text-xs text-slate-500">{col.empty}</p>
                  ) : (
                    <div className="space-y-3">
                      {col.items.map((s) => (
                        <div key={s.skill} className="space-y-1.5">
                          <div className="flex items-center justify-between text-sm">
                            <span className="font-medium">{s.skill}</span>
                            <span className={`rounded-full px-2 py-0.5 text-[11px] font-bold ${col.pill}`}>
                              {s.user_level}/{s.required_level}
                            </span>
                          </div>
                          <div className="h-2 rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                            <div className={`h-full rounded-full ${col.bar}`} style={{ width: `${(s.user_level / Math.max(s.required_level, 1)) * 100}%` }} />
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              ))}
            </div>

            {/* Recommended Learning Resources */}
            {(report.recommended_courses || []).length > 0 && (
              <div className="card p-6 space-y-4">
                <h3 className="font-display text-lg font-bold">Recommended Learning Resources to Close Your Gaps</h3>
                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {report.recommended_courses.map((c) => (
                    <a
                      key={c.id}
                      href={c.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="group rounded-xl border border-slate-200 dark:border-slate-800 p-4 hover:border-indigo-400 hover:shadow-md transition flex flex-col justify-between gap-3"
                    >
                      <div className="space-y-2">
                        <div className="flex items-center justify-between">
                          <span className="badge-gradient text-[11px]">{c.platform}</span>
                          <ExternalLink className="h-4 w-4 text-slate-400 group-hover:text-indigo-600" />
                        </div>
                        <h4 className="font-semibold text-sm">{c.title}</h4>
                        {(c.covers_missing || []).length > 0 && (
                          <p className="text-[11px] text-emerald-600 dark:text-emerald-400 font-semibold">
                            Covers: {c.covers_missing.join(', ')}
                          </p>
                        )}
                      </div>
                      <div className="flex gap-2 text-xs text-slate-500">
                        <span>{c.difficulty}</span>•<span>{c.duration}</span>
                        {c.is_free && <span className="text-emerald-600 font-semibold">• Free</span>}
                      </div>
                    </a>
                  ))}
                </div>
              </div>
            )}
          </>
        )}
      </div>
    </DashboardLayout>
  );
}
