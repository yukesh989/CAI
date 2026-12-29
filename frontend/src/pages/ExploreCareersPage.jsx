import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Search, Bookmark, BookmarkCheck, GitCompare, X, TrendingUp,
  DollarSign, ArrowRight, Filter
} from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import PublicLayout from '../layouts/PublicLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api, formatSalary } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../hooks/useToast';

export default function ExploreCareersPage() {
  const { isAuthenticated } = useAuth();
  const { success, error } = useToast();

  const [careers, setCareers] = useState([]);
  const [categories, setCategories] = useState([]);
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState('All');
  const [skillFilter, setSkillFilter] = useState('All');
  const [loading, setLoading] = useState(true);

  const [compareIds, setCompareIds] = useState([]);
  const [compareData, setCompareData] = useState(null);
  const [showCompare, setShowCompare] = useState(false);

  const loadCareers = async () => {
    try {
      const qs = new URLSearchParams();
      if (search.trim()) qs.set('search', search.trim());
      if (category !== 'All') qs.set('category', category);
      if (skillFilter !== 'All') qs.set('skill', skillFilter);
      const res = await api.get(`/careers?${qs.toString()}`);
      setCareers(res.careers || []);
      if (res.categories?.length) setCategories(res.categories);
    } catch (err) {
      error(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    const t = setTimeout(loadCareers, 200);
    return () => clearTimeout(t);
  }, [search, category, skillFilter]);

  const toggleSave = async (careerId) => {
    if (!isAuthenticated) {
      error('Please log in to save careers to favourites.');
      return;
    }
    try {
      const res = await api.post(`/student/saved-careers/${careerId}`, {});
      setCareers((prev) => prev.map((c) => (c.id === careerId ? { ...c, is_saved: res.saved } : c)));
      success(res.message);
    } catch (err) {
      error(err.message);
    }
  };

  const toggleCompare = (id) => {
    setCompareIds((prev) => {
      if (prev.includes(id)) return prev.filter((x) => x !== id);
      if (prev.length >= 3) {
        error('You can compare up to 3 careers at once.');
        return prev;
      }
      return [...prev, id];
    });
  };

  const openCompare = async () => {
    if (compareIds.length < 2) {
      error('Select at least 2 careers to compare.');
      return;
    }
    try {
      const res = await api.get(`/careers/compare?ids=${compareIds.join(',')}`);
      setCompareData(res.careers || []);
      setShowCompare(true);
    } catch (err) {
      error(err.message);
    }
  };

  const commonSkills = ['All', 'Python', 'SQL', 'JavaScript', 'React', 'Machine Learning', 'AWS', 'Figma', 'Excel', 'Cybersecurity', 'Networking', 'Communication', 'Project Management'];

  const content = (
    <div className={isAuthenticated ? 'space-y-6' : 'mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-10 space-y-6'}>
      {!isAuthenticated && (
        <div className="space-y-2 text-center max-w-2xl mx-auto pb-4">
          <span className="badge-gradient">Career Library</span>
          <h1 className="font-display text-3xl sm:text-4xl font-extrabold">Explore 16+ Modern Career Paths</h1>
          <p className="text-slate-600 dark:text-slate-400">Filter by category or skill, compare roles side-by-side, and discover your ideal fit.</p>
        </div>
      )}

      {/* Search & Filters */}
      <div className="card p-4 sm:p-5 space-y-3">
        <div className="grid md:grid-cols-12 gap-3">
          <div className="md:col-span-6 relative">
            <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
            <input
              className="input-field pl-10"
              placeholder="Search careers, skills, or categories (e.g. AI, Designer, Python)..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
          <div className="md:col-span-3">
            <select className="input-field" value={category} onChange={(e) => setCategory(e.target.value)}>
              <option value="All">All Categories</option>
              {categories.map((cat) => <option key={cat} value={cat}>{cat}</option>)}
            </select>
          </div>
          <div className="md:col-span-3">
            <select className="input-field" value={skillFilter} onChange={(e) => setSkillFilter(e.target.value)}>
              {commonSkills.map((sk) => <option key={sk} value={sk}>{sk === 'All' ? 'Filter by Skill: All' : sk}</option>)}
            </select>
          </div>
        </div>

        <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500">
          <span className="flex items-center gap-1.5"><Filter className="h-3.5 w-3.5" /> Showing <strong>{careers.length}</strong> careers</span>
          {compareIds.length > 0 && (
            <div className="flex items-center gap-2">
              <span className="font-semibold text-indigo-600 dark:text-indigo-400">{compareIds.length} selected for comparison</span>
              <button onClick={() => setCompareIds([])} className="text-slate-400 hover:text-rose-500">Clear</button>
              <button onClick={openCompare} className="btn-primary text-xs py-1.5 px-3">
                <GitCompare className="h-3.5 w-3.5" /> Compare Now
              </button>
            </div>
          )}
        </div>
      </div>

      {loading ? (
        <LoadingSpinner label="Loading careers..." />
      ) : careers.length === 0 ? (
        <div className="card p-10 text-center space-y-2">
          <p className="font-semibold">No careers match your filters.</p>
          <button onClick={() => { setSearch(''); setCategory('All'); setSkillFilter('All'); }} className="btn-secondary text-xs">Reset Filters</button>
        </div>
      ) : (
        <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-5">
          {careers.map((c) => {
            const isComp = compareIds.includes(c.id);
            return (
              <div key={c.id} className={`card p-5 flex flex-col justify-between hover:shadow-card hover:-translate-y-0.5 ${isComp ? 'ring-2 ring-indigo-500 border-indigo-400' : ''}`}>
                <div className="space-y-3">
                  <div className="flex items-start justify-between gap-2">
                    <span className="badge-gradient text-[11px]">{c.category}</span>
                    <button
                      onClick={() => toggleSave(c.id)}
                      title={c.is_saved ? 'Remove from favourites' : 'Save to favourites'}
                      className="rounded-lg p-1.5 hover:bg-slate-100 dark:hover:bg-slate-800 transition"
                    >
                      {c.is_saved
                        ? <BookmarkCheck className="h-4 w-4 text-indigo-600 dark:text-indigo-400" />
                        : <Bookmark className="h-4 w-4 text-slate-400" />}
                    </button>
                  </div>

                  <div>
                    <Link to={`/careers/${c.id}`} className="font-display text-lg font-bold text-slate-900 dark:text-white hover:text-indigo-600 dark:hover:text-indigo-400 transition">
                      {c.title}
                    </Link>
                    <p className="mt-1 text-xs text-slate-600 dark:text-slate-400 line-clamp-2">{c.short_description}</p>
                  </div>

                  <div className="flex flex-wrap gap-3 text-xs">
                    <span className="inline-flex items-center gap-1 font-semibold text-emerald-600 dark:text-emerald-400">
                      <DollarSign className="h-3.5 w-3.5" /> {formatSalary(c.salary_min, c.salary_max)}
                    </span>
                    <span className="inline-flex items-center gap-1 text-blue-600 dark:text-blue-400 font-medium">
                      <TrendingUp className="h-3.5 w-3.5" /> {c.growth_outlook}
                    </span>
                  </div>

                  <div className="flex flex-wrap gap-1.5 pt-1">
                    {(c.required_skills || []).slice(0, 4).map((s) => (
                      <span key={s.name} className="rounded-md bg-slate-100 dark:bg-slate-800 px-2 py-0.5 text-[11px] font-medium text-slate-700 dark:text-slate-300">
                        {s.name}
                      </span>
                    ))}
                    {(c.required_skills || []).length > 4 && (
                      <span className="rounded-md bg-slate-100 dark:bg-slate-800 px-2 py-0.5 text-[11px] text-slate-500">
                        +{c.required_skills.length - 4} more
                      </span>
                    )}
                  </div>
                </div>

                <div className="flex items-center justify-between gap-2 pt-4 mt-4 border-t border-slate-100 dark:border-slate-800">
                  <button
                    onClick={() => toggleCompare(c.id)}
                    className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold transition ${
                      isComp
                        ? 'bg-indigo-600 text-white'
                        : 'bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-indigo-50 dark:hover:bg-indigo-500/20'
                    }`}
                  >
                    <GitCompare className="h-3.5 w-3.5" /> {isComp ? 'Selected' : 'Compare'}
                  </button>
                  <Link to={`/careers/${c.id}`} className="inline-flex items-center gap-1 text-xs font-bold text-indigo-600 dark:text-indigo-400 hover:underline">
                    Details <ArrowRight className="h-3.5 w-3.5" />
                  </Link>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Comparison Modal */}
      {showCompare && compareData && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/70 backdrop-blur-sm p-4">
          <div className="relative w-full max-w-5xl max-h-[88vh] overflow-y-auto rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-2xl p-6 sm:p-8 space-y-6 animate-slide-up">
            <div className="flex items-center justify-between">
              <h2 className="font-display text-2xl font-extrabold">Career Comparison</h2>
              <button onClick={() => setShowCompare(false)} className="rounded-xl p-2 hover:bg-slate-100 dark:hover:bg-slate-800">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-sm border-collapse">
                <thead>
                  <tr className="border-b border-slate-200 dark:border-slate-800">
                    <th className="py-3 pr-4 text-left text-xs font-semibold uppercase text-slate-500 w-36">Attribute</th>
                    {compareData.map((c) => (
                      <th key={c.id} className="py-3 px-4 text-left font-display text-base font-bold text-indigo-700 dark:text-indigo-300">
                        {c.title}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500">Category</td>
                    {compareData.map((c) => <td key={c.id} className="py-3 px-4">{c.category}</td>)}
                  </tr>
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500">Salary Range</td>
                    {compareData.map((c) => <td key={c.id} className="py-3 px-4 font-semibold text-emerald-600 dark:text-emerald-400">{formatSalary(c.salary_min, c.salary_max)}</td>)}
                  </tr>
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500">Growth Outlook</td>
                    {compareData.map((c) => <td key={c.id} className="py-3 px-4">{c.growth_outlook}</td>)}
                  </tr>
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500">Demand Score</td>
                    {compareData.map((c) => <td key={c.id} className="py-3 px-4 font-bold">{c.demand_score}/100</td>)}
                  </tr>
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500">Education</td>
                    {compareData.map((c) => <td key={c.id} className="py-3 px-4 text-xs">{c.education_requirements}</td>)}
                  </tr>
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500">Work Styles</td>
                    {compareData.map((c) => <td key={c.id} className="py-3 px-4 text-xs">{(c.work_environments || []).join(', ')}</td>)}
                  </tr>
                  <tr>
                    <td className="py-3 pr-4 font-semibold text-slate-500 align-top">Top Skills</td>
                    {compareData.map((c) => (
                      <td key={c.id} className="py-3 px-4 align-top">
                        <div className="flex flex-wrap gap-1">
                          {(c.required_skills || []).slice(0, 7).map((s) => (
                            <span key={s.name} className="rounded bg-indigo-50 dark:bg-indigo-500/15 px-2 py-0.5 text-[11px] font-medium text-indigo-700 dark:text-indigo-300">
                              {s.name}
                            </span>
                          ))}
                        </div>
                      </td>
                    ))}
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  );

  return isAuthenticated ? (
    <DashboardLayout title="Explore Careers" subtitle="Search, filter, bookmark, and compare career paths side-by-side">
      {content}
    </DashboardLayout>
  ) : (
    <PublicLayout>{content}</PublicLayout>
  );
}
