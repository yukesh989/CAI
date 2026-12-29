import React, { useEffect, useState } from 'react';
import { Search, ExternalLink, Star, Sparkles, BookOpen } from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';

export default function CoursesPage() {
  const { error } = useToast();
  const [tab, setTab] = useState('recommended'); // recommended | all
  const [recommended, setRecommended] = useState([]);
  const [missingSkills, setMissingSkills] = useState([]);
  const [allCourses, setAllCourses] = useState([]);
  const [platforms, setPlatforms] = useState([]);
  const [search, setSearch] = useState('');
  const [difficulty, setDifficulty] = useState('All');
  const [platform, setPlatform] = useState('All');
  const [freeOnly, setFreeOnly] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      try {
        const [recRes, allRes] = await Promise.all([
          api.get('/courses/recommended'),
          api.get('/courses'),
        ]);
        setRecommended(recRes.courses || []);
        setMissingSkills(recRes.missing_skills_targeted || []);
        setAllCourses(allRes.courses || []);
        setPlatforms(allRes.platforms || []);
      } catch (err) {
        error(err.message);
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  const displayed = (tab === 'recommended' ? recommended : allCourses).filter((c) => {
    if (difficulty !== 'All' && c.difficulty !== difficulty) return false;
    if (platform !== 'All' && c.platform !== platform) return false;
    if (freeOnly && !c.is_free) return false;
    if (search.trim()) {
      const q = search.toLowerCase();
      const hay = `${c.title} ${c.platform} ${c.description} ${(c.skill_tags || []).join(' ')}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  return (
    <DashboardLayout
      title="Course Recommendations"
      subtitle="Verified courses from official platforms matched to your career goals and missing skills"
    >
      <div className="space-y-6">
        {/* Tabs + Search */}
        <div className="card p-4 sm:p-5 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="inline-flex rounded-xl bg-slate-100 dark:bg-slate-800 p-1">
              <button
                onClick={() => setTab('recommended')}
                className={`inline-flex items-center gap-1.5 rounded-lg px-4 py-2 text-xs font-semibold transition ${
                  tab === 'recommended' ? 'bg-white dark:bg-slate-900 text-indigo-600 dark:text-indigo-400 shadow-sm' : 'text-slate-600 dark:text-slate-400'
                }`}
              >
                <Sparkles className="h-3.5 w-3.5" /> Recommended for Me ({recommended.length})
              </button>
              <button
                onClick={() => setTab('all')}
                className={`inline-flex items-center gap-1.5 rounded-lg px-4 py-2 text-xs font-semibold transition ${
                  tab === 'all' ? 'bg-white dark:bg-slate-900 text-indigo-600 dark:text-indigo-400 shadow-sm' : 'text-slate-600 dark:text-slate-400'
                }`}
              >
                <BookOpen className="h-3.5 w-3.5" /> All Verified Courses ({allCourses.length})
              </button>
            </div>

            <label className="inline-flex items-center gap-2 text-xs font-semibold cursor-pointer">
              <input type="checkbox" checked={freeOnly} onChange={(e) => setFreeOnly(e.target.checked)} className="rounded accent-indigo-600 h-4 w-4" />
              Free courses only
            </label>
          </div>

          <div className="grid md:grid-cols-12 gap-3">
            <div className="md:col-span-6 relative">
              <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
              <input className="input-field pl-10" placeholder="Search courses or skills (e.g. SQL, Python, Figma)..." value={search} onChange={(e) => setSearch(e.target.value)} />
            </div>
            <div className="md:col-span-3">
              <select className="input-field" value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
                <option value="All">All Levels</option>
                <option value="Beginner">Beginner</option>
                <option value="Intermediate">Intermediate</option>
                <option value="Advanced">Advanced</option>
              </select>
            </div>
            <div className="md:col-span-3">
              <select className="input-field" value={platform} onChange={(e) => setPlatform(e.target.value)}>
                <option value="All">All Platforms</option>
                {platforms.map((p) => <option key={p} value={p}>{p}</option>)}
              </select>
            </div>
          </div>

          {tab === 'recommended' && missingSkills.length > 0 && (
            <div className="flex flex-wrap items-center gap-1.5 text-xs">
              <span className="font-semibold text-slate-500 mr-1">Targeting missing skills:</span>
              {missingSkills.slice(0, 7).map((ms) => (
                <span key={ms} className="rounded-full bg-amber-50 dark:bg-amber-500/15 px-2.5 py-0.5 text-[11px] font-semibold text-amber-700 dark:text-amber-300 capitalize">
                  {ms}
                </span>
              ))}
            </div>
          )}
        </div>

        {loading ? (
          <LoadingSpinner label="Loading verified courses..." />
        ) : displayed.length === 0 ? (
          <div className="card p-10 text-center text-sm text-slate-500">No courses match your filters.</div>
        ) : (
          <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-5">
            {displayed.map((c) => (
              <div key={c.id} className="card p-5 flex flex-col justify-between hover:shadow-card hover:-translate-y-0.5">
                <div className="space-y-3">
                  <div className="flex items-start justify-between gap-2">
                    <span className="badge-gradient text-[11px]">{c.platform}</span>
                    <div className="flex items-center gap-2">
                      {c.is_free && (
                        <span className="rounded-full bg-emerald-50 dark:bg-emerald-500/15 px-2.5 py-0.5 text-[11px] font-bold text-emerald-700 dark:text-emerald-300">
                          FREE
                        </span>
                      )}
                      <span className="inline-flex items-center gap-1 text-xs font-bold text-amber-500">
                        <Star className="h-3.5 w-3.5 fill-amber-400" /> {c.rating}
                      </span>
                    </div>
                  </div>

                  <div>
                    <h3 className="font-display font-bold text-base text-slate-900 dark:text-white leading-snug">{c.title}</h3>
                    <p className="mt-1.5 text-xs text-slate-600 dark:text-slate-400 line-clamp-3">{c.description}</p>
                  </div>

                  {(c.matched_missing_skills || []).length > 0 && (
                    <p className="text-[11px] font-semibold text-indigo-600 dark:text-indigo-400">
                      Closes gap: {c.matched_missing_skills.join(', ')}
                    </p>
                  )}

                  <div className="flex flex-wrap gap-1.5">
                    {(c.skill_tags || []).slice(0, 4).map((t) => (
                      <span key={t} className="rounded-md bg-slate-100 dark:bg-slate-800 px-2 py-0.5 text-[11px] font-medium text-slate-600 dark:text-slate-300">
                        {t}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="pt-4 mt-4 border-t border-slate-100 dark:border-slate-800 flex items-center justify-between gap-2">
                  <div className="text-xs text-slate-500">
                    <span className="font-semibold text-slate-700 dark:text-slate-300">{c.difficulty}</span> • {c.duration}
                  </div>
                  <a
                    href={c.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="btn-primary text-xs py-1.5 px-3"
                  >
                    Open Course <ExternalLink className="h-3.5 w-3.5" />
                  </a>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </DashboardLayout>
  );
}
