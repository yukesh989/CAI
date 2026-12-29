import React, { useEffect, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { CheckCircle2, Circle, Clock, Trophy, Map } from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';

const PHASE_COLORS = {
  Foundation: 'bg-blue-100 text-blue-700 dark:bg-blue-500/20 dark:text-blue-300',
  'Core Skills': 'bg-indigo-100 text-indigo-700 dark:bg-indigo-500/20 dark:text-indigo-300',
  Specialization: 'bg-purple-100 text-purple-700 dark:bg-purple-500/20 dark:text-purple-300',
  Portfolio: 'bg-cyan-100 text-cyan-700 dark:bg-cyan-500/20 dark:text-cyan-300',
  'Career Prep': 'bg-amber-100 text-amber-700 dark:bg-amber-500/20 dark:text-amber-300',
  Launch: 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/20 dark:text-emerald-300',
};

export default function RoadmapPage() {
  const [params, setParams] = useSearchParams();
  const { success, error } = useToast();
  const [data, setData] = useState(null);
  const [selectedCareerId, setSelectedCareerId] = useState(params.get('career') || '');
  const [loading, setLoading] = useState(true);

  const loadRoadmap = async (cid) => {
    setLoading(true);
    try {
      const qs = cid ? `?career_id=${cid}` : '';
      const res = await api.get(`/roadmap${qs}`);
      setData(res);
      if (!cid && res.career?.id) {
        setSelectedCareerId(String(res.career.id));
      }
    } catch (err) {
      error(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadRoadmap(params.get('career') || '');
  }, []);

  const handleCareerChange = (cid) => {
    setSelectedCareerId(cid);
    setParams({ career: cid }, { replace: true });
    loadRoadmap(cid);
  };

  const toggleStep = async (step) => {
    const nextCompleted = !step.completed;
    try {
      const res = await api.put('/roadmap/progress', {
        roadmap_id: step.id,
        completed: nextCompleted,
      });
      setData((prev) => ({
        ...prev,
        completed_steps: res.completed_steps,
        progress_percentage: res.progress_percentage,
        steps: prev.steps.map((s) =>
          s.id === step.id ? { ...s, completed: nextCompleted } : s
        ),
      }));
      success(nextCompleted ? `Step ${step.step_number} marked complete! 🎉` : `Step ${step.step_number} reopened`);
    } catch (err) {
      error(err.message);
    }
  };

  if (loading && !data) {
    return (
      <DashboardLayout title="Career Roadmap" subtitle="Your step-by-step personalized learning checklist">
        <LoadingSpinner label="Loading career roadmap..." />
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout
      title="Personalized Career Roadmap"
      subtitle="Check off each milestone as you progress toward job readiness"
    >
      <div className="max-w-4xl space-y-6">
        {/* Header Card */}
        <div className="rounded-3xl bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-700 p-6 sm:p-8 text-white shadow-xl space-y-5">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="inline-flex items-center gap-1.5 rounded-full bg-white/20 px-3 py-1 text-xs font-semibold">
                <Map className="h-3.5 w-3.5" /> Interactive Roadmap
              </div>
              <h2 className="font-display text-2xl sm:text-3xl font-extrabold">{data?.career?.title} Roadmap</h2>
              <p className="text-sm text-indigo-100">{data?.career?.short_description}</p>
            </div>
            <div className="sm:w-64 shrink-0">
              <label className="block text-[11px] font-semibold uppercase text-indigo-200 mb-1">Switch Career</label>
              <select
                value={selectedCareerId}
                onChange={(e) => handleCareerChange(e.target.value)}
                className="w-full rounded-xl border border-white/25 bg-white/15 px-3 py-2.5 text-sm font-medium text-white backdrop-blur focus:outline-none focus:ring-2 focus:ring-white/40"
              >
                {(data?.available_careers || []).map((c) => (
                  <option key={c.id} value={c.id} className="text-slate-900">{c.title}</option>
                ))}
              </select>
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex items-center justify-between text-sm font-semibold">
              <span>{data?.completed_steps} of {data?.total_steps} steps completed</span>
              <span className="flex items-center gap-1.5">
                {data?.progress_percentage === 100 && <Trophy className="h-4 w-4 text-amber-300" />}
                {data?.progress_percentage}%
              </span>
            </div>
            <div className="h-3 w-full rounded-full bg-white/20 overflow-hidden">
              <div
                className="h-full rounded-full bg-gradient-to-r from-emerald-300 to-cyan-300 transition-all duration-500"
                style={{ width: `${data?.progress_percentage || 0}%` }}
              />
            </div>
          </div>
        </div>

        {/* Vertical Timeline Steps */}
        <div className="relative space-y-4">
          {(data?.steps || []).map((step, idx) => (
            <div key={step.id} className="relative flex gap-4">
              {/* Connector line */}
              {idx < data.steps.length - 1 && (
                <div className={`absolute left-[19px] top-12 bottom-[-18px] w-0.5 ${step.completed ? 'bg-emerald-400' : 'bg-slate-200 dark:bg-slate-800'}`} />
              )}

              {/* Check Node */}
              <button
                onClick={() => toggleStep(step)}
                title={step.completed ? 'Mark incomplete' : 'Mark complete'}
                className="relative z-10 mt-4 shrink-0 focus:outline-none transition-transform active:scale-90"
              >
                {step.completed ? (
                  <CheckCircle2 className="h-10 w-10 text-emerald-500 bg-white dark:bg-slate-950 rounded-full" />
                ) : (
                  <div className="h-10 w-10 rounded-full bg-white dark:bg-slate-900 border-2 border-indigo-400 flex items-center justify-center font-display text-sm font-extrabold text-indigo-600 dark:text-indigo-400 hover:bg-indigo-50 transition">
                    {step.step_number}
                  </div>
                )}
              </button>

              {/* Step Card */}
              <div
                onClick={() => toggleStep(step)}
                className={`flex-1 card p-5 cursor-pointer transition-all hover:shadow-card ${
                  step.completed
                    ? 'border-emerald-200 dark:border-emerald-800/70 bg-emerald-50/30 dark:bg-emerald-950/10'
                    : 'hover:border-indigo-300 dark:hover:border-indigo-500/40'
                }`}
              >
                <div className="flex flex-wrap items-center justify-between gap-2 mb-1.5">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className={`rounded-full px-2.5 py-0.5 text-[11px] font-bold ${PHASE_COLORS[step.phase] || PHASE_COLORS.Foundation}`}>
                      {step.phase}
                    </span>
                    <span className="text-xs font-semibold text-slate-500 flex items-center gap-1">
                      <Clock className="h-3.5 w-3.5" /> {step.estimated_duration}
                    </span>
                  </div>
                  <span className={`text-xs font-bold ${step.completed ? 'text-emerald-600 dark:text-emerald-400' : 'text-slate-400'}`}>
                    {step.completed ? 'Completed ✓' : 'Click to complete'}
                  </span>
                </div>
                <h3 className={`font-display text-lg font-bold ${step.completed ? 'line-through text-slate-500 dark:text-slate-400' : 'text-slate-900 dark:text-white'}`}>
                  Step {step.step_number}: {step.title}
                </h3>
                <p className="mt-1 text-sm text-slate-600 dark:text-slate-400 leading-relaxed">{step.description}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </DashboardLayout>
  );
}
