import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, Cell
} from 'recharts';
import { ArrowLeft, ArrowRight, CheckCircle2, Sparkles, RotateCcw, Award } from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';

const COLORS = ['#4f46e5', '#6366f1', '#7c3aed', '#2563eb', '#06b6d4', '#8b5cf6', '#10b981', '#ec4899'];

export default function AssessmentPage() {
  const { success, error } = useToast();
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState({});
  const [currentIdx, setCurrentIdx] = useState(0);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [results, setResults] = useState(null);
  const [mode, setMode] = useState('loading'); // quiz | results

  useEffect(() => {
    (async () => {
      try {
        const [qRes, rRes] = await Promise.all([
          api.get('/assessment/questions'),
          api.get('/assessment/results'),
        ]);
        const qs = qRes.questions || [];
        setQuestions(qs);
        const prefilled = {};
        qs.forEach((q) => {
          if (q.selected_option) prefilled[q.id] = q.selected_option;
        });
        setAnswers(prefilled);
        if (rRes.completed && rRes.trait_profile) {
          setResults(rRes);
          setMode('results');
        } else {
          setMode('quiz');
        }
      } catch (err) {
        error(err.message);
        setMode('quiz');
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  const handleSelect = (qId, val) => {
    setAnswers((prev) => ({ ...prev, [qId]: val }));
  };

  const handleSubmit = async () => {
    const answeredEntries = Object.entries(answers);
    if (answeredEntries.length < Math.min(questions.length, 10)) {
      error(`Please answer at least ${Math.min(questions.length, 10)} questions before submitting.`);
      return;
    }
    setSubmitting(true);
    try {
      const payload = {
        answers: answeredEntries.map(([qid, opt]) => ({
          question_id: Number(qid),
          selected_option: opt,
        })),
      };
      const res = await api.post('/assessment/submit', payload);
      setResults({
        completed: true,
        trait_profile: res.trait_profile,
        top_strengths: res.top_strengths,
        recommendations: res.recommendations,
      });
      setMode('results');
      success('Assessment completed! Your AI career profile has been updated.');
    } catch (err) {
      error(err.message);
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <DashboardLayout title="AI Career Assessment" subtitle="Discover your strengths, personality, and work style">
        <LoadingSpinner label="Loading assessment questions..." />
      </DashboardLayout>
    );
  }

  if (mode === 'results' && results) {
    const chartData = Object.entries(results.trait_profile || {}).map(([k, v]) => ({
      name: k.replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()),
      score: v,
    }));

    return (
      <DashboardLayout title="Assessment Results" subtitle="Your structured personality & interest trait profile">
        <div className="space-y-6 max-w-5xl">
          <div className="rounded-3xl bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-700 p-6 sm:p-8 text-white shadow-xl">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div className="space-y-2">
                <div className="inline-flex items-center gap-1.5 rounded-full bg-white/20 px-3 py-1 text-xs font-semibold">
                  <Award className="h-3.5 w-3.5" /> Assessment Complete
                </div>
                <h2 className="font-display text-2xl sm:text-3xl font-extrabold">Your Top Strengths Unlocked</h2>
                <div className="flex flex-wrap gap-2 pt-1">
                  {(results.top_strengths || []).map((s) => (
                    <span key={s} className="rounded-full bg-white/20 backdrop-blur px-3.5 py-1 text-sm font-semibold">
                      ★ {s}
                    </span>
                  ))}
                </div>
              </div>
              <div className="flex flex-wrap gap-2.5">
                <button
                  onClick={() => { setCurrentIdx(0); setMode('quiz'); }}
                  className="inline-flex items-center gap-2 rounded-xl border border-white/30 bg-white/10 px-4 py-2.5 text-sm font-semibold text-white hover:bg-white/20 transition"
                >
                  <RotateCcw className="h-4 w-4" /> Retake Assessment
                </button>
                <Link
                  to="/recommendations"
                  className="inline-flex items-center gap-2 rounded-xl bg-white px-5 py-2.5 text-sm font-bold text-indigo-700 hover:bg-indigo-50 transition"
                >
                  <Sparkles className="h-4 w-4" /> View AI Recommendations
                </Link>
              </div>
            </div>
          </div>

          <div className="card p-6">
            <h3 className="font-display text-lg font-bold mb-1">Trait Score Breakdown (0 – 100)</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400 mb-5">These scores contribute directly (15% weight) to your ML career recommendations</p>
            <div className="h-80">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData} layout="vertical" margin={{ left: 30, right: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" strokeOpacity={0.15} />
                  <XAxis type="number" domain={[0, 100]} tick={{ fill: '#64748b', fontSize: 12 }} />
                  <YAxis type="category" dataKey="name" width={135} tick={{ fill: '#64748b', fontSize: 12 }} />
                  <Tooltip formatter={(val) => [`${val}%`, 'Score']} contentStyle={{ borderRadius: 12, border: 'none', boxShadow: '0 10px 25px rgba(0,0,0,0.12)' }} />
                  <Bar dataKey="score" radius={[0, 8, 8, 0]}>
                    {chartData.map((_, i) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>
      </DashboardLayout>
    );
  }

  const q = questions[currentIdx];
  const answeredCount = Object.keys(answers).length;
  const progress = questions.length ? Math.round(((currentIdx + 1) / questions.length) * 100) : 0;

  return (
    <DashboardLayout title="AI Career Assessment" subtitle="Answer honestly—there are no right or wrong choices">
      {q ? (
        <div className="max-w-3xl mx-auto space-y-6">
          {/* Progress header */}
          <div className="card p-5 space-y-3">
            <div className="flex items-center justify-between text-sm">
              <span className="font-semibold text-slate-700 dark:text-slate-200">
                Question {currentIdx + 1} of {questions.length}
              </span>
              <span className="text-xs font-bold text-indigo-600 dark:text-indigo-400">
                {answeredCount}/{questions.length} answered ({progress}%)
              </span>
            </div>
            <div className="h-2.5 w-full rounded-full bg-slate-100 dark:bg-slate-800 overflow-hidden">
              <div
                className="h-full rounded-full bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-600 transition-all duration-300"
                style={{ width: `${progress}%` }}
              />
            </div>
            {/* Quick dots */}
            <div className="flex flex-wrap gap-1.5 pt-1">
              {questions.map((item, idx) => {
                const isDone = Boolean(answers[item.id]);
                const isCurrent = idx === currentIdx;
                return (
                  <button
                    key={item.id}
                    type="button"
                    onClick={() => setCurrentIdx(idx)}
                    className={`h-6 w-6 rounded-md text-[10px] font-bold transition ${
                      isCurrent
                        ? 'bg-indigo-600 text-white ring-2 ring-indigo-300'
                        : isDone
                        ? 'bg-emerald-100 dark:bg-emerald-500/20 text-emerald-700 dark:text-emerald-300'
                        : 'bg-slate-100 dark:bg-slate-800 text-slate-500'
                    }`}
                  >
                    {idx + 1}
                  </button>
                );
              })}
            </div>
          </div>

          {/* Question Card */}
          <div className="card p-6 sm:p-8 space-y-6 animate-fade-in">
            <div className="space-y-2">
              <span className="badge-gradient capitalize">{q.dimension.replace(/_/g, ' ')}</span>
              <h2 className="font-display text-xl sm:text-2xl font-bold text-slate-900 dark:text-white leading-snug">
                {q.question_text}
              </h2>
            </div>

            <div className="space-y-3">
              {q.options.map((opt) => {
                const selected = answers[q.id] === opt.value;
                return (
                  <button
                    key={opt.value}
                    type="button"
                    onClick={() => handleSelect(q.id, opt.value)}
                    className={`w-full flex items-center gap-4 rounded-2xl border p-4 text-left transition-all ${
                      selected
                        ? 'border-indigo-500 bg-indigo-50 dark:bg-indigo-500/15 ring-2 ring-indigo-500/20 shadow-sm'
                        : 'border-slate-200 dark:border-slate-700 hover:border-indigo-300 dark:hover:border-indigo-500/40 hover:bg-slate-50 dark:hover:bg-slate-800/50'
                    }`}
                  >
                    <span
                      className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl text-sm font-bold ${
                        selected
                          ? 'bg-gradient-to-br from-blue-600 to-purple-600 text-white'
                          : 'bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300'
                      }`}
                    >
                      {opt.value}
                    </span>
                    <span className="text-sm sm:text-base font-medium text-slate-800 dark:text-slate-100 flex-1">
                      {opt.label}
                    </span>
                    {selected && <CheckCircle2 className="h-5 w-5 text-indigo-600 dark:text-indigo-400 shrink-0" />}
                  </button>
                );
              })}
            </div>

            <div className="flex items-center justify-between pt-4 border-t border-slate-100 dark:border-slate-800">
              <button
                type="button"
                disabled={currentIdx === 0}
                onClick={() => setCurrentIdx((i) => Math.max(0, i - 1))}
                className="btn-secondary disabled:opacity-40"
              >
                <ArrowLeft className="h-4 w-4" /> Previous
              </button>

              {currentIdx < questions.length - 1 ? (
                <button
                  type="button"
                  onClick={() => setCurrentIdx((i) => Math.min(questions.length - 1, i + 1))}
                  className="btn-primary"
                >
                  Next <ArrowRight className="h-4 w-4" />
                </button>
              ) : (
                <button
                  type="button"
                  disabled={submitting}
                  onClick={handleSubmit}
                  className="btn-primary px-6"
                >
                  <Sparkles className="h-4 w-4" />
                  {submitting ? 'Analyzing Profile...' : 'Submit Assessment'}
                </button>
              )}
            </div>
          </div>

          {answeredCount >= Math.min(questions.length, 10) && currentIdx < questions.length - 1 && (
            <div className="text-center">
              <button onClick={handleSubmit} disabled={submitting} className="text-xs font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">
                Finish & Submit Now ({answeredCount}/{questions.length} answered) →
              </button>
            </div>
          )}
        </div>
      ) : (
        <div className="card p-10 text-center">No assessment questions found.</div>
      )}
    </DashboardLayout>
  );
}
