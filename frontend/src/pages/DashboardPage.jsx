import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, PieChart, Pie, Cell,
  CartesianGrid, RadarChart, PolarGrid, PolarAngleAxis, Radar
} from 'recharts';
import {
  Sparkles, UserCheck, ClipboardCheck, Map, ArrowRight, ExternalLink,
  Clock, TrendingUp, Bookmark, RefreshCw
} from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import StatCard from '../components/StatCard';
import LoadingSpinner from '../components/LoadingSpinner';
import { api, formatSalary } from '../services/api';
import { useToast } from '../hooks/useToast';

const PIE_COLORS = ['#4f46e5', '#7c3aed', '#2563eb', '#06b6d4', '#10b981', '#f59e0b', '#ec4899'];

export default function DashboardPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const { success, error } = useToast();

  const loadDashboard = async () => {
    try {
      const res = await api.get('/student/dashboard');
      setData(res);
    } catch (err) {
      error(err.message || 'Failed to load dashboard');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDashboard();
  }, []);

  const handleGenerate = async () => {
    setGenerating(true);
    try {
      await api.post('/recommendations/generate', {});
      success('Fresh AI recommendations generated!');
      await loadDashboard();
    } catch (err) {
      error(err.message);
    } finally {
      setGenerating(false);
    }
  };

  if (loading) {
    return (
      <DashboardLayout title="Student Dashboard" subtitle="Your personalized AI career command center">
        <LoadingSpinner label="Loading your dashboard insights..." />
      </DashboardLayout>
    );
  }

  const recs = data?.recommendations || [];
  const topProgress = data?.top_career_progress;
  const traitData = data?.assessment_summary
    ? Object.entries(data.assessment_summary).map(([k, v]) => ({
        trait: k.replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()).replace('Skills', '').trim(),
        score: v,
      }))
    : [];

  return (
    <DashboardLayout
      title={`Welcome back, ${data?.user?.full_name?.split(' ')[0] || 'Student'} 👋`}
      subtitle="Track your strengths, AI matches, skill gaps, and roadmap progress"
    >
      <div className="space-y-6">
        {/* Welcome Hero Banner */}
        <div className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-700 p-6 sm:p-8 text-white shadow-xl shadow-indigo-500/20">
          <div className="pointer-events-none absolute -right-12 -top-12 h-56 w-56 rounded-full bg-white/10 blur-2xl" />
          <div className="relative flex flex-col lg:flex-row lg:items-center justify-between gap-6">
            <div className="space-y-2 max-w-2xl">
              <div className="inline-flex items-center gap-1.5 rounded-full bg-white/20 px-3 py-1 text-xs font-semibold backdrop-blur">
                <Sparkles className="h-3.5 w-3.5" /> AI Career Intelligence Active
              </div>
              <h2 className="font-display text-2xl sm:text-3xl font-extrabold">
                {recs.length > 0
                  ? `Your #1 AI Match: ${recs[0].title} (${recs[0].match_score}%)`
                  : 'Complete your profile & assessment to unlock Top 5 AI matches'}
              </h2>
              <p className="text-sm sm:text-base text-indigo-100">
                {recs.length > 0
                  ? recs[0].explanation
                  : 'Our Scikit-learn engine analyzes your skills, interests, education, assessment answers, and career goals.'}
              </p>
            </div>
            <div className="flex flex-wrap gap-3 shrink-0">
              <button
                onClick={handleGenerate}
                disabled={generating}
                className="inline-flex items-center gap-2 rounded-xl bg-white px-5 py-2.5 text-sm font-bold text-indigo-700 shadow-lg hover:bg-indigo-50 transition"
              >
                <RefreshCw className={`h-4 w-4 ${generating ? 'animate-spin' : ''}`} />
                {generating ? 'Analyzing...' : recs.length ? 'Refresh AI Matches' : 'Generate Matches'}
              </button>
              <Link
                to="/assessment"
                className="inline-flex items-center gap-2 rounded-xl border border-white/30 bg-white/10 px-5 py-2.5 text-sm font-semibold text-white backdrop-blur hover:bg-white/20 transition"
              >
                <ClipboardCheck className="h-4 w-4" />
                {data?.assessment_completed ? 'Retake Quiz' : 'Take Assessment'}
              </Link>
            </div>
          </div>
        </div>

        {/* Stat Cards */}
        <div className="grid sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <StatCard
            title="Profile Completion"
            value={`${data?.profile_completion || 0}%`}
            subtitle={data?.profile_completion === 100 ? 'All sections complete' : 'Update profile for better matches'}
            icon={UserCheck}
            color="indigo"
            badge={
              <div className="h-2 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                <div className="h-full rounded-full bg-gradient-to-r from-blue-600 to-indigo-600 transition-all" style={{ width: `${data?.profile_completion || 0}%` }} />
              </div>
            }
          />
          <StatCard
            title="Assessment Status"
            value={data?.assessment_completed ? 'Completed' : 'Pending'}
            subtitle={data?.assessment_completed ? 'Trait profile saved to ML engine' : '25 quick MCQs (~5 mins)'}
            icon={ClipboardCheck}
            color={data?.assessment_completed ? 'emerald' : 'amber'}
          />
          <StatCard
            title="Roadmap Progress"
            value={topProgress ? `${topProgress.percentage}%` : '0%'}
            subtitle={topProgress ? `${topProgress.completed_steps}/${topProgress.total_steps} steps for ${topProgress.career_title}` : 'Start your career roadmap'}
            icon={Map}
            color="purple"
          />
          <StatCard
            title="Saved Careers"
            value={data?.saved_careers_count || 0}
            subtitle={`${data?.completed_roadmap_steps || 0} total milestones completed`}
            icon={Bookmark}
            color="blue"
          />
        </div>

        {/* Top 5 Recommendations + Trait Radar */}
        <div className="grid xl:grid-cols-12 gap-6">
          <div className="xl:col-span-7 card p-6">
            <div className="flex items-center justify-between mb-5">
              <div>
                <h3 className="font-display text-lg font-bold">Top 5 Recommended Careers</h3>
                <p className="text-xs text-slate-500 dark:text-slate-400">Weighted ML matching scores calculated from your profile</p>
              </div>
              <Link to="/recommendations" className="text-xs font-semibold text-indigo-600 dark:text-indigo-400 hover:underline flex items-center gap-1">
                Full Breakdown <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </div>

            {recs.length === 0 ? (
              <div className="text-center py-10 space-y-3">
                <p className="text-sm text-slate-500 dark:text-slate-400">No recommendations generated yet.</p>
                <button onClick={handleGenerate} className="btn-primary text-xs">
                  <Sparkles className="h-4 w-4" /> Run AI Recommendation Engine
                </button>
              </div>
            ) : (
              <div className="space-y-3.5">
                {recs.map((rec) => (
                  <Link
                    key={rec.career_id}
                    to={`/careers/${rec.career_id}`}
                    className="block rounded-xl border border-slate-200/80 dark:border-slate-800 p-4 hover:border-indigo-300 dark:hover:border-indigo-500/50 hover:bg-indigo-50/30 dark:hover:bg-indigo-950/20 transition"
                  >
                    <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
                      <div className="flex items-center gap-3">
                        <span className="flex h-7 w-7 items-center justify-center rounded-lg bg-gradient-to-br from-blue-600 to-purple-600 text-xs font-bold text-white">
                          #{rec.rank_position}
                        </span>
                        <div>
                          <h4 className="font-semibold text-slate-900 dark:text-white">{rec.title}</h4>
                          <p className="text-xs text-slate-500 dark:text-slate-400">{rec.category} • {formatSalary(rec.salary_min, rec.salary_max)}</p>
                        </div>
                      </div>
                      <span className="inline-flex items-center gap-1 rounded-full bg-indigo-50 dark:bg-indigo-500/15 px-3 py-1 text-sm font-extrabold text-indigo-700 dark:text-indigo-300">
                        {rec.match_score}% Match
                      </span>
                    </div>
                    <div className="h-2 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-600 transition-all duration-500"
                        style={{ width: `${rec.match_score}%` }}
                      />
                    </div>
                  </Link>
                ))}
              </div>
            )}
          </div>

          <div className="xl:col-span-5 card p-6">
            <h3 className="font-display text-lg font-bold mb-1">Personality & Trait Profile</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400 mb-4">From your 25-question career assessment</p>
            {traitData.length > 0 ? (
              <div className="h-72">
                <ResponsiveContainer width="100%" height="100%">
                  <RadarChart data={traitData}>
                    <PolarGrid stroke="#64748b" strokeOpacity={0.25} />
                    <PolarAngleAxis dataKey="trait" tick={{ fill: '#64748b', fontSize: 11 }} />
                    <Radar name="Score" dataKey="score" stroke="#6366f1" fill="#6366f1" fillOpacity={0.35} />
                    <Tooltip contentStyle={{ borderRadius: 12, border: 'none', boxShadow: '0 10px 25px rgba(0,0,0,0.12)' }} />
                  </RadarChart>
                </ResponsiveContainer>
              </div>
            ) : (
              <div className="h-64 flex flex-col items-center justify-center text-center gap-3">
                <ClipboardCheck className="h-10 w-10 text-indigo-400" />
                <p className="text-sm text-slate-500 dark:text-slate-400 max-w-xs">
                  Complete the career assessment to visualize your 8 psychometric strengths.
                </p>
                <Link to="/assessment" className="btn-primary text-xs">Start Assessment</Link>
              </div>
            )}
          </div>
        </div>

        {/* Skills Analysis Chart + Interest Distribution */}
        <div className="grid lg:grid-cols-12 gap-6">
          <div className="lg:col-span-7 card p-6">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h3 className="font-display text-lg font-bold">Skills Proficiency Analysis</h3>
                <p className="text-xs text-slate-500 dark:text-slate-400">Self-rated proficiency (1 = Beginner, 5 = Expert)</p>
              </div>
              <Link to="/skill-gap" className="text-xs font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">
                View Skill Gap →
              </Link>
            </div>
            {(data?.skills_chart || []).length > 0 ? (
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={data.skills_chart} margin={{ top: 8, right: 12, left: -16, bottom: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" strokeOpacity={0.15} />
                    <XAxis dataKey="name" tick={{ fill: '#64748b', fontSize: 11 }} angle={-15} textAnchor="end" interval={0} />
                    <YAxis domain={[0, 5]} ticks={[0, 1, 2, 3, 4, 5]} tick={{ fill: '#64748b', fontSize: 11 }} />
                    <Tooltip
                      formatter={(val) => [`${val} / 5`, 'Proficiency']}
                      labelFormatter={(_, payload) => payload?.[0]?.payload?.full_name || ''}
                      contentStyle={{ borderRadius: 12, border: 'none', boxShadow: '0 10px 25px rgba(0,0,0,0.12)' }}
                    />
                    <Bar dataKey="level" radius={[8, 8, 0, 0]} fill="url(#skillGrad)" />
                    <defs>
                      <linearGradient id="skillGrad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stopColor="#6366f1" />
                        <stop offset="100%" stopColor="#9333ea" />
                      </linearGradient>
                    </defs>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            ) : (
              <div className="h-56 flex flex-col items-center justify-center gap-3 text-center">
                <p className="text-sm text-slate-500">Add your technical and soft skills in your profile to visualize them here.</p>
                <Link to="/profile" className="btn-secondary text-xs">Update Skills</Link>
              </div>
            )}
          </div>

          <div className="lg:col-span-5 card p-6">
            <h3 className="font-display text-lg font-bold mb-1">Interest Distribution</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400 mb-3">Relative intensity across your selected domains</p>
            {(data?.interests_chart || []).length > 0 ? (
              <div className="h-64 flex items-center">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={data.interests_chart}
                      dataKey="value"
                      nameKey="name"
                      cx="50%"
                      cy="50%"
                      innerRadius={52}
                      outerRadius={86}
                      paddingAngle={3}
                    >
                      {data.interests_chart.map((_, i) => (
                        <Cell key={i} fill={PIE_COLORS[i % PIE_COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip contentStyle={{ borderRadius: 12, border: 'none', boxShadow: '0 10px 25px rgba(0,0,0,0.12)' }} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            ) : (
              <div className="h-56 flex flex-col items-center justify-center gap-3 text-center">
                <p className="text-sm text-slate-500">Select your career interests to unlock distribution analytics.</p>
                <Link to="/profile" className="btn-secondary text-xs">Select Interests</Link>
              </div>
            )}
            {(data?.interests_chart || []).length > 0 && (
              <div className="flex flex-wrap gap-2 mt-2 justify-center">
                {data.interests_chart.map((it, i) => (
                  <span key={it.name} className="inline-flex items-center gap-1.5 text-xs text-slate-600 dark:text-slate-300">
                    <span className="h-2.5 w-2.5 rounded-full" style={{ backgroundColor: PIE_COLORS[i % PIE_COLORS.length] }} />
                    {it.name}
                  </span>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Recommended Courses & Recently Viewed */}
        <div className="grid lg:grid-cols-12 gap-6">
          <div className="lg:col-span-8 card p-6">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h3 className="font-display text-lg font-bold">Recommended Courses</h3>
                <p className="text-xs text-slate-500 dark:text-slate-400">Official verified courses tailored to your goals</p>
              </div>
              <Link to="/courses" className="text-xs font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">
                View All →
              </Link>
            </div>
            <div className="grid sm:grid-cols-2 gap-3.5">
              {(data?.recommended_courses || []).slice(0, 4).map((c) => (
                <a
                  key={c.id}
                  href={c.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="group rounded-xl border border-slate-200/80 dark:border-slate-800 p-4 hover:border-indigo-300 dark:hover:border-indigo-500/40 hover:shadow-md transition"
                >
                  <div className="flex items-start justify-between gap-2">
                    <span className="rounded-md bg-indigo-50 dark:bg-indigo-500/15 px-2 py-0.5 text-[11px] font-semibold text-indigo-700 dark:text-indigo-300">
                      {c.platform}
                    </span>
                    <ExternalLink className="h-3.5 w-3.5 text-slate-400 group-hover:text-indigo-600 shrink-0" />
                  </div>
                  <h4 className="mt-2 font-semibold text-sm text-slate-900 dark:text-white line-clamp-2">{c.title}</h4>
                  <div className="mt-2 flex items-center gap-3 text-xs text-slate-500 dark:text-slate-400">
                    <span>{c.difficulty}</span>
                    <span>•</span>
                    <span>{c.duration}</span>
                    {c.is_free && <span className="text-emerald-600 dark:text-emerald-400 font-semibold">Free</span>}
                  </div>
                </a>
              ))}
            </div>
          </div>

          <div className="lg:col-span-4 card p-6">
            <h3 className="font-display text-lg font-bold mb-1">Recently Viewed Careers</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400 mb-4">Quickly revisit explored paths</p>
            {(data?.recently_viewed || []).length > 0 ? (
              <div className="space-y-3">
                {data.recently_viewed.map((rv) => (
                  <Link
                    key={rv.id}
                    to={`/careers/${rv.id}`}
                    className="flex items-center justify-between rounded-xl border border-slate-200/70 dark:border-slate-800 p-3 hover:bg-slate-50 dark:hover:bg-slate-800/60 transition"
                  >
                    <div className="min-w-0">
                      <p className="font-semibold text-sm truncate">{rv.title}</p>
                      <p className="text-xs text-slate-500 dark:text-slate-400 flex items-center gap-1 mt-0.5">
                        <TrendingUp className="h-3 w-3 text-emerald-500" /> {rv.growth_outlook}
                      </p>
                    </div>
                    <Clock className="h-4 w-4 text-slate-400 shrink-0" />
                  </Link>
                ))}
              </div>
            ) : (
              <div className="py-10 text-center space-y-2">
                <p className="text-sm text-slate-500">You haven't viewed any careers yet.</p>
                <Link to="/careers" className="btn-secondary text-xs">Explore Careers</Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </DashboardLayout>
  );
}
