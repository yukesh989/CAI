import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Save, Sparkles, User, GraduationCap, Wrench, Heart, Target, Plus, X } from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import LoadingSpinner from '../components/LoadingSpinner';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';
import { useAuth } from '../context/AuthContext';

export default function ProfilePage() {
  const { success, error } = useToast();
  const { refreshUser } = useAuth();
  const navigate = useNavigate();

  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [catalogSkills, setCatalogSkills] = useState([]);
  const [catalogInterests, setCatalogInterests] = useState([]);
  const [skillFilter, setSkillFilter] = useState('');

  const [form, setForm] = useState({
    full_name: '',
    email: '',
    age: '',
    location: '',
    education_level: "Bachelor's Degree",
    degree: '',
    department: '',
    college_name: '',
    cgpa: '',
    cgpa_scale: '10.0',
    favourite_subjects: '',
    programming_languages: '',
    communication_level: 3,
    leadership_level: 3,
    problem_solving_level: 3,
    analytical_level: 3,
    preferred_job_role: '',
    expected_salary: '',
    preferred_work_environment: 'Hybrid',
    career_goals: '',
    skills: [], // [{ skill_id, name, proficiency }]
    interests: [], // [{ interest_id, name, intensity }]
    profile_completion: 0,
  });

  useEffect(() => {
    (async () => {
      try {
        const [prof, cats] = await Promise.all([
          api.get('/student/profile'),
          api.get('/student/catalogs'),
        ]);
        setCatalogSkills(cats.skills || []);
        setCatalogInterests(cats.interests || []);
        setForm({
          full_name: prof.full_name || '',
          email: prof.email || '',
          age: prof.age ?? '',
          location: prof.location || '',
          education_level: prof.education_level || "Bachelor's Degree",
          degree: prof.degree || '',
          department: prof.department || '',
          college_name: prof.college_name || '',
          cgpa: prof.cgpa ?? '',
          cgpa_scale: prof.cgpa_scale || '10.0',
          favourite_subjects: prof.favourite_subjects || '',
          programming_languages: prof.programming_languages || '',
          communication_level: prof.communication_level || 3,
          leadership_level: prof.leadership_level || 3,
          problem_solving_level: prof.problem_solving_level || 3,
          analytical_level: prof.analytical_level || 3,
          preferred_job_role: prof.preferred_job_role || '',
          expected_salary: prof.expected_salary ?? '',
          preferred_work_environment: prof.preferred_work_environment || 'Hybrid',
          career_goals: prof.career_goals || '',
          skills: prof.skills || [],
          interests: prof.interests || [],
          profile_completion: prof.profile_completion || 0,
        });
      } catch (err) {
        error(err.message);
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  const toggleSkill = (sk) => {
    setForm((prev) => {
      const exists = prev.skills.find((s) => s.skill_id === sk.id);
      if (exists) {
        return { ...prev, skills: prev.skills.filter((s) => s.skill_id !== sk.id) };
      }
      return { ...prev, skills: [...prev.skills, { skill_id: sk.id, name: sk.name, category: sk.category, proficiency: 3 }] };
    });
  };

  const setSkillProficiency = (skillId, proficiency) => {
    setForm((prev) => ({
      ...prev,
      skills: prev.skills.map((s) => (s.skill_id === skillId ? { ...s, proficiency: Number(proficiency) } : s)),
    }));
  };

  const toggleInterest = (it) => {
    setForm((prev) => {
      const exists = prev.interests.find((x) => x.interest_id === it.id);
      if (exists) {
        return { ...prev, interests: prev.interests.filter((x) => x.interest_id !== it.id) };
      }
      return { ...prev, interests: [...prev.interests, { interest_id: it.id, name: it.name, intensity: 4 }] };
    });
  };

  const setInterestIntensity = (id, intensity) => {
    setForm((prev) => ({
      ...prev,
      interests: prev.interests.map((x) => (x.interest_id === id ? { ...x, intensity: Number(intensity) } : x)),
    }));
  };

  const handleSave = async (e, runRecsAfter = false) => {
    e.preventDefault();
    setSaving(true);
    try {
      const payload = {
        full_name: form.full_name,
        age: form.age ? Number(form.age) : null,
        location: form.location,
        education_level: form.education_level,
        degree: form.degree,
        department: form.department,
        college_name: form.college_name,
        cgpa: form.cgpa ? Number(form.cgpa) : null,
        cgpa_scale: form.cgpa_scale,
        favourite_subjects: form.favourite_subjects,
        programming_languages: form.programming_languages,
        communication_level: Number(form.communication_level),
        leadership_level: Number(form.leadership_level),
        problem_solving_level: Number(form.problem_solving_level),
        analytical_level: Number(form.analytical_level),
        preferred_job_role: form.preferred_job_role,
        expected_salary: form.expected_salary ? Number(form.expected_salary) : null,
        preferred_work_environment: form.preferred_work_environment,
        career_goals: form.career_goals,
        skills: form.skills.map((s) => ({ skill_id: s.skill_id, proficiency: s.proficiency })),
        interests: form.interests.map((i) => ({ interest_id: i.interest_id, intensity: i.intensity })),
      };
      const updated = await api.put('/student/profile', payload);
      setForm((prev) => ({ ...prev, profile_completion: updated.profile_completion }));
      await refreshUser();
      success(`Profile saved! (${updated.profile_completion}% complete)`);
      if (runRecsAfter) {
        await api.post('/recommendations/generate', {});
        success('Updated AI recommendations generated!');
        navigate('/recommendations');
      }
    } catch (err) {
      error(err.message);
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <DashboardLayout title="My Profile" subtitle="Keep your profile updated for the most accurate AI career matches">
        <LoadingSpinner label="Loading your profile..." />
      </DashboardLayout>
    );
  }

  const filteredCatalogSkills = catalogSkills.filter((sk) =>
    sk.name.toLowerCase().includes(skillFilter.toLowerCase()) ||
    sk.category.toLowerCase().includes(skillFilter.toLowerCase())
  );

  return (
    <DashboardLayout title="Student Profile" subtitle="Personalize your academic, skill, interest, and career preferences">
      <form onSubmit={(e) => handleSave(e, false)} className="space-y-6 max-w-5xl">
        {/* Completion Header */}
        <div className="card p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-gradient-to-r from-indigo-50/70 to-purple-50/70 dark:from-indigo-950/30 dark:to-purple-950/30">
          <div className="space-y-1 flex-1">
            <div className="flex items-center justify-between max-w-md text-sm font-semibold">
              <span>Profile Completion</span>
              <span className="text-indigo-600 dark:text-indigo-400">{form.profile_completion}%</span>
            </div>
            <div className="h-2.5 max-w-md rounded-full bg-white dark:bg-slate-800 overflow-hidden">
              <div className="h-full rounded-full bg-gradient-to-r from-blue-600 to-purple-600 transition-all" style={{ width: `${form.profile_completion}%` }} />
            </div>
          </div>
          <div className="flex gap-2.5">
            <button type="submit" disabled={saving} className="btn-secondary">
              <Save className="h-4 w-4" /> Save Profile
            </button>
            <button type="button" onClick={(e) => handleSave(e, true)} disabled={saving} className="btn-primary">
              <Sparkles className="h-4 w-4" /> Save & Get AI Matches
            </button>
          </div>
        </div>

        {/* 1. Personal Info */}
        <div className="card p-6 space-y-4">
          <div className="flex items-center gap-2.5 pb-2 border-b border-slate-100 dark:border-slate-800">
            <User className="h-5 w-5 text-indigo-600" />
            <h2 className="font-display text-lg font-bold">Personal Information</h2>
          </div>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="sm:col-span-2">
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Full Name</label>
              <input className="input-field" value={form.full_name} onChange={(e) => setForm({ ...form, full_name: e.target.value })} required />
            </div>
            <div className="sm:col-span-2">
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Email</label>
              <input className="input-field opacity-70 cursor-not-allowed" value={form.email} disabled />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Age</label>
              <input type="number" min="14" max="80" className="input-field" placeholder="21" value={form.age} onChange={(e) => setForm({ ...form, age: e.target.value })} />
            </div>
            <div className="sm:col-span-3">
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Location</label>
              <input className="input-field" placeholder="City, Country" value={form.location} onChange={(e) => setForm({ ...form, location: e.target.value })} />
            </div>
          </div>
        </div>

        {/* 2. Academic Info */}
        <div className="card p-6 space-y-4">
          <div className="flex items-center gap-2.5 pb-2 border-b border-slate-100 dark:border-slate-800">
            <GraduationCap className="h-5 w-5 text-indigo-600" />
            <h2 className="font-display text-lg font-bold">Academic Information</h2>
          </div>
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Education Level</label>
              <select className="input-field" value={form.education_level} onChange={(e) => setForm({ ...form, education_level: e.target.value })}>
                <option>High School</option>
                <option>Diploma</option>
                <option>Bachelor's Degree</option>
                <option>Master's Degree</option>
                <option>PhD / Doctorate</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Degree</label>
              <input className="input-field" placeholder="e.g. B.Tech, BCA, BBA, B.Des" value={form.degree} onChange={(e) => setForm({ ...form, degree: e.target.value })} />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Department / Major</label>
              <input className="input-field" placeholder="e.g. Computer Science" value={form.department} onChange={(e) => setForm({ ...form, department: e.target.value })} />
            </div>
            <div className="sm:col-span-2">
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">College / University</label>
              <input className="input-field" placeholder="Your college or university name" value={form.college_name} onChange={(e) => setForm({ ...form, college_name: e.target.value })} />
            </div>
            <div className="grid grid-cols-2 gap-2">
              <div>
                <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">CGPA / %</label>
                <input type="number" step="0.01" className="input-field" placeholder="8.5" value={form.cgpa} onChange={(e) => setForm({ ...form, cgpa: e.target.value })} />
              </div>
              <div>
                <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Scale</label>
                <select className="input-field" value={form.cgpa_scale} onChange={(e) => setForm({ ...form, cgpa_scale: e.target.value })}>
                  <option value="10.0">10.0</option>
                  <option value="4.0">4.0</option>
                  <option value="100%">100%</option>
                </select>
              </div>
            </div>
            <div className="sm:col-span-3">
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Favourite Subjects</label>
              <input className="input-field" placeholder="e.g. Machine Learning, Statistics, UI Design, Economics" value={form.favourite_subjects} onChange={(e) => setForm({ ...form, favourite_subjects: e.target.value })} />
            </div>
          </div>
        </div>

        {/* 3. Skills */}
        <div className="card p-6 space-y-5">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-2 border-b border-slate-100 dark:border-slate-800">
            <div className="flex items-center gap-2.5">
              <Wrench className="h-5 w-5 text-indigo-600" />
              <h2 className="font-display text-lg font-bold">Skills & Proficiency</h2>
            </div>
            <span className="text-xs font-semibold text-indigo-600 dark:text-indigo-400">{form.skills.length} skills selected</span>
          </div>

          <div>
            <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Programming Languages (comma-separated)</label>
            <input className="input-field" placeholder="e.g. Python, JavaScript, SQL, Java" value={form.programming_languages} onChange={(e) => setForm({ ...form, programming_languages: e.target.value })} />
          </div>

          {/* Selected Skills with Proficiency Sliders */}
          {form.skills.length > 0 && (
            <div className="grid sm:grid-cols-2 gap-3">
              {form.skills.map((s) => (
                <div key={s.skill_id} className="rounded-xl border border-indigo-200/70 dark:border-indigo-500/30 bg-indigo-50/40 dark:bg-indigo-950/20 p-3 space-y-1.5">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-semibold text-slate-800 dark:text-slate-100">{s.name}</span>
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-bold text-indigo-600 dark:text-indigo-400">{s.proficiency}/5</span>
                      <button type="button" onClick={() => setForm((p) => ({ ...p, skills: p.skills.filter((x) => x.skill_id !== s.skill_id) }))} className="text-slate-400 hover:text-rose-500">
                        <X className="h-3.5 w-3.5" />
                      </button>
                    </div>
                  </div>
                  <input type="range" min="1" max="5" value={s.proficiency} onChange={(e) => setSkillProficiency(s.skill_id, e.target.value)} className="w-full accent-indigo-600" />
                </div>
              ))}
            </div>
          )}

          {/* Add Skills Picker */}
          <div className="space-y-2.5">
            <input className="input-field" placeholder="Search skills to add (e.g. React, SQL, Figma, AWS, Excel)..." value={skillFilter} onChange={(e) => setSkillFilter(e.target.value)} />
            <div className="flex flex-wrap gap-2 max-h-48 overflow-y-auto p-1">
              {filteredCatalogSkills.map((sk) => {
                const selected = form.skills.some((s) => s.skill_id === sk.id);
                return (
                  <button
                    type="button"
                    key={sk.id}
                    onClick={() => toggleSkill(sk)}
                    className={`inline-flex items-center gap-1 rounded-full px-3 py-1.5 text-xs font-medium transition ${
                      selected
                        ? 'bg-indigo-600 text-white shadow-sm'
                        : 'bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-indigo-100 dark:hover:bg-indigo-500/20'
                    }`}
                  >
                    {!selected && <Plus className="h-3 w-3" />}
                    {sk.name}
                  </button>
                );
              })}
            </div>
          </div>

          {/* Core Soft Skills Sliders */}
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4 pt-3 border-t border-slate-100 dark:border-slate-800">
            {[
              { key: 'communication_level', label: 'Communication' },
              { key: 'leadership_level', label: 'Leadership' },
              { key: 'problem_solving_level', label: 'Problem Solving' },
              { key: 'analytical_level', label: 'Analytical Thinking' },
            ].map(({ key, label }) => (
              <div key={key} className="space-y-1">
                <div className="flex justify-between text-xs font-semibold">
                  <span>{label}</span>
                  <span className="text-purple-600 dark:text-purple-400">{form[key]}/5</span>
                </div>
                <input type="range" min="1" max="5" value={form[key]} onChange={(e) => setForm({ ...form, [key]: Number(e.target.value) })} className="w-full accent-purple-600" />
              </div>
            ))}
          </div>
        </div>

        {/* 4. Interests */}
        <div className="card p-6 space-y-4">
          <div className="flex items-center gap-2.5 pb-2 border-b border-slate-100 dark:border-slate-800">
            <Heart className="h-5 w-5 text-purple-600" />
            <h2 className="font-display text-lg font-bold">Areas of Interest</h2>
          </div>
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
            {catalogInterests.map((it) => {
              const sel = form.interests.find((x) => x.interest_id === it.id);
              return (
                <div
                  key={it.id}
                  onClick={() => !sel && toggleInterest(it)}
                  className={`rounded-xl border p-3.5 transition cursor-pointer ${
                    sel
                      ? 'border-purple-400 dark:border-purple-500/60 bg-purple-50/50 dark:bg-purple-950/20'
                      : 'border-slate-200 dark:border-slate-800 hover:border-purple-300'
                  }`}
                >
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <p className="font-semibold text-sm">{it.name}</p>
                      <p className="text-[11px] text-slate-500 dark:text-slate-400">{it.description}</p>
                    </div>
                    {sel && (
                      <button type="button" onClick={(e) => { e.stopPropagation(); toggleInterest(it); }} className="text-slate-400 hover:text-rose-500">
                        <X className="h-4 w-4" />
                      </button>
                    )}
                  </div>
                  {sel && (
                    <div className="mt-2.5 flex items-center gap-2" onClick={(e) => e.stopPropagation()}>
                      <span className="text-[11px] font-semibold text-purple-700 dark:text-purple-300">Intensity {sel.intensity}/5</span>
                      <input type="range" min="1" max="5" value={sel.intensity} onChange={(e) => setInterestIntensity(it.id, e.target.value)} className="flex-1 accent-purple-600" />
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>

        {/* 5. Career Preferences */}
        <div className="card p-6 space-y-4">
          <div className="flex items-center gap-2.5 pb-2 border-b border-slate-100 dark:border-slate-800">
            <Target className="h-5 w-5 text-blue-600" />
            <h2 className="font-display text-lg font-bold">Career Preferences</h2>
          </div>
          <div className="grid sm:grid-cols-3 gap-4">
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Preferred Job Role</label>
              <input className="input-field" placeholder="e.g. Data Scientist, UI/UX Designer" value={form.preferred_job_role} onChange={(e) => setForm({ ...form, preferred_job_role: e.target.value })} />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Expected Salary (USD / yr)</label>
              <input type="number" className="input-field" placeholder="85000" value={form.expected_salary} onChange={(e) => setForm({ ...form, expected_salary: e.target.value })} />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Work Environment</label>
              <select className="input-field" value={form.preferred_work_environment} onChange={(e) => setForm({ ...form, preferred_work_environment: e.target.value })}>
                <option value="Remote">Remote</option>
                <option value="Hybrid">Hybrid</option>
                <option value="On-site">On-site</option>
                <option value="Freelance">Freelance</option>
                <option value="Any">Any</option>
              </select>
            </div>
            <div className="sm:col-span-3">
              <label className="block text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1.5">Career Goals</label>
              <textarea rows={3} className="input-field" placeholder="Describe your ambitions, dream industries, or impact you want to make..." value={form.career_goals} onChange={(e) => setForm({ ...form, career_goals: e.target.value })} />
            </div>
          </div>
        </div>

        <div className="flex flex-wrap justify-end gap-3 pb-8">
          <button type="submit" disabled={saving} className="btn-secondary">
            <Save className="h-4 w-4" /> Save Changes
          </button>
          <button type="button" onClick={(e) => handleSave(e, true)} disabled={saving} className="btn-primary px-6">
            <Sparkles className="h-4 w-4" /> Save & Regenerate Recommendations
          </button>
        </div>
      </form>
    </DashboardLayout>
  );
}
