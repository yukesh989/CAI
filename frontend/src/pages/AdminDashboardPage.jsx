import React, { useEffect, useState } from 'react';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid,
  PieChart, Pie, Cell
} from 'recharts';
import {
  Users, ClipboardCheck, Sparkles, BookOpen, Briefcase, Trash2,
  Plus, ShieldCheck, BarChart3, HelpCircle
} from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import StatCard from '../components/StatCard';
import LoadingSpinner from '../components/LoadingSpinner';
import { api, formatSalary } from '../services/api';
import { useToast } from '../hooks/useToast';

const PIE_COLORS = ['#4f46e5', '#7c3aed', '#2563eb', '#06b6d4', '#10b981', '#f59e0b'];

export default function AdminDashboardPage() {
  const { success, error } = useToast();
  const [tab, setTab] = useState('overview'); // overview | users | careers | courses | questions
  const [stats, setStats] = useState(null);
  const [users, setUsers] = useState([]);
  const [careers, setCareers] = useState([]);
  const [courses, setCourses] = useState([]);
  const [questions, setQuestions] = useState([]);
  const [loading, setLoading] = useState(true);

  // Simple create forms
  const [newCareer, setNewCareer] = useState({ title: '', category: 'Data & AI', short_description: '', description: '', education_requirements: "Bachelor's Degree in CS/IT or equivalent", salary_min: 70000, salary_max: 130000, growth_outlook: 'High (+18%)' });
  const [newCourse, setNewCourse] = useState({ title: '', platform: 'Coursera', description: '', difficulty: 'Beginner', duration: '6 weeks', url: 'https://www.coursera.org/', is_free: true });

  const loadAll = async () => {
    try {
      const [sRes, uRes, cRes, coRes, qRes] = await Promise.all([
        api.get('/admin/dashboard'),
        api.get('/admin/users'),
        api.get('/careers'),
        api.get('/courses'),
        api.get('/admin/questions'),
      ]);
      setStats(sRes);
      setUsers(uRes.users || []);
      setCareers(cRes.careers || []);
      setCourses(coRes.courses || []);
      setQuestions(qRes.questions || []);
    } catch (err) {
      error(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadAll();
  }, []);

  const toggleUserActive = async (u) => {
    try {
      await api.put(`/admin/users/${u.id}`, { is_active: !u.is_active });
      success(`User ${u.is_active ? 'deactivated' : 'activated'}.`);
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  const deleteUser = async (id) => {
    if (!window.confirm('Delete this user permanently?')) return;
    try {
      await api.del(`/admin/users/${id}`);
      success('User deleted.');
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  const addCareer = async (e) => {
    e.preventDefault();
    try {
      await api.post('/admin/careers', {
        ...newCareer,
        salary_min: Number(newCareer.salary_min),
        salary_max: Number(newCareer.salary_max),
        responsibilities: ['Deliver core domain solutions', 'Collaborate with cross-functional teams'],
        interest_tags: ['Technology'],
      });
      success('Career added!');
      setNewCareer({ title: '', category: 'Data & AI', short_description: '', description: '', education_requirements: "Bachelor's Degree in CS/IT or equivalent", salary_min: 70000, salary_max: 130000, growth_outlook: 'High (+18%)' });
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  const deleteCareer = async (id) => {
    if (!window.confirm('Delete this career?')) return;
    try {
      await api.del(`/admin/careers/${id}`);
      success('Career deleted.');
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  const addCourse = async (e) => {
    e.preventDefault();
    try {
      await api.post('/admin/courses', newCourse);
      success('Course added!');
      setNewCourse({ title: '', platform: 'Coursera', description: '', difficulty: 'Beginner', duration: '6 weeks', url: 'https://www.coursera.org/', is_free: true });
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  const deleteCourse = async (id) => {
    if (!window.confirm('Delete this course?')) return;
    try {
      await api.del(`/admin/courses/${id}`);
      success('Course deleted.');
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  const deleteQuestion = async (id) => {
    if (!window.confirm('Delete this assessment question?')) return;
    try {
      await api.del(`/admin/questions/${id}`);
      success('Question deleted.');
      loadAll();
    } catch (err) {
      error(err.message);
    }
  };

  if (loading) {
    return (
      <DashboardLayout title="Admin Dashboard" subtitle="Platform analytics & content management">
        <LoadingSpinner label="Loading admin analytics..." />
      </DashboardLayout>
    );
  }

  const m = stats?.metrics || {};
  const tabs = [
    { id: 'overview', label: 'Analytics', icon: BarChart3 },
    { id: 'users', label: `Users (${users.length})`, icon: Users },
    { id: 'careers', label: `Careers (${careers.length})`, icon: Briefcase },
    { id: 'courses', label: `Courses (${courses.length})`, icon: BookOpen },
    { id: 'questions', label: `Questions (${questions.length})`, icon: HelpCircle },
  ];

  return (
    <DashboardLayout title="Admin Dashboard" subtitle="Role-based management for students, careers, courses & assessments">
      <div className="space-y-6">
        {/* Tabs */}
        <div className="flex flex-wrap gap-2">
          {tabs.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              onClick={() => setTab(id)}
              className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold transition ${
                tab === id
                  ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-md'
                  : 'bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:border-indigo-400'
              }`}
            >
              <Icon className="h-4 w-4" /> {label}
            </button>
          ))}
        </div>

        {/* OVERVIEW */}
        {tab === 'overview' && (
          <div className="space-y-6">
            <div className="grid sm:grid-cols-2 xl:grid-cols-4 gap-4">
              <StatCard title="Registered Students" value={m.total_students || 0} subtitle={`${m.total_admins || 0} admin accounts`} icon={Users} color="indigo" />
              <StatCard title="Completed Assessments" value={m.completed_assessments || 0} subtitle={`Across ${m.total_questions || 0} active MCQs`} icon={ClipboardCheck} color="emerald" />
              <StatCard title="Generated Recommendations" value={m.generated_recommendations || 0} subtitle="Stored ML career matches" icon={Sparkles} color="purple" />
              <StatCard title="Careers & Courses" value={`${m.total_careers || 0} / ${m.total_courses || 0}`} subtitle={`${m.total_chats || 0} chatbot messages`} icon={ShieldCheck} color="blue" />
            </div>

            <div className="grid lg:grid-cols-2 gap-6">
              <div className="card p-6">
                <h3 className="font-display text-lg font-bold mb-4">Popular Career Categories</h3>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <PieChart>
                      <Pie data={stats?.popular_categories || []} dataKey="count" nameKey="name" cx="50%" cy="50%" outerRadius={90} label>
                        {(stats?.popular_categories || []).map((_, i) => <Cell key={i} fill={PIE_COLORS[i % PIE_COLORS.length]} />)}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              </div>

              <div className="card p-6">
                <h3 className="font-display text-lg font-bold mb-4">Most Recommended Careers</h3>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={stats?.top_recommended_careers || []} margin={{ left: -16, bottom: 20 }}>
                      <CartesianGrid strokeDasharray="3 3" strokeOpacity={0.15} />
                      <XAxis dataKey="title" tick={{ fontSize: 10, fill: '#64748b' }} angle={-15} textAnchor="end" interval={0} />
                      <YAxis allowDecimals={false} tick={{ fontSize: 11, fill: '#64748b' }} />
                      <Tooltip />
                      <Bar dataKey="count" fill="#6366f1" radius={[6, 6, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* USERS */}
        {tab === 'users' && (
          <div className="card overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-slate-50 dark:bg-slate-800/60 text-xs uppercase text-slate-500">
                <tr>
                  <th className="px-5 py-3 text-left">Name</th>
                  <th className="px-5 py-3 text-left">Email</th>
                  <th className="px-5 py-3 text-left">Role</th>
                  <th className="px-5 py-3 text-left">Profile</th>
                  <th className="px-5 py-3 text-left">Assessment</th>
                  <th className="px-5 py-3 text-left">Status</th>
                  <th className="px-5 py-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {users.map((u) => (
                  <tr key={u.id} className="hover:bg-slate-50/70 dark:hover:bg-slate-800/30">
                    <td className="px-5 py-3 font-semibold">{u.full_name}</td>
                    <td className="px-5 py-3 text-slate-500">{u.email}</td>
                    <td className="px-5 py-3"><span className="badge-gradient capitalize">{u.role}</span></td>
                    <td className="px-5 py-3">{u.profile_completion}%</td>
                    <td className="px-5 py-3">{u.assessment_completed ? '✓ Done' : 'Pending'}</td>
                    <td className="px-5 py-3">
                      <span className={`rounded-full px-2.5 py-0.5 text-xs font-bold ${u.is_active ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/20 dark:text-emerald-300' : 'bg-rose-100 text-rose-700'}`}>
                        {u.is_active ? 'Active' : 'Disabled'}
                      </span>
                    </td>
                    <td className="px-5 py-3 text-right space-x-2">
                      <button onClick={() => toggleUserActive(u)} className="text-xs font-semibold text-indigo-600 hover:underline">
                        {u.is_active ? 'Disable' : 'Enable'}
                      </button>
                      <button onClick={() => deleteUser(u.id)} className="text-rose-500 hover:text-rose-700">
                        <Trash2 className="h-4 w-4 inline" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* CAREERS */}
        {tab === 'careers' && (
          <div className="space-y-6">
            <form onSubmit={addCareer} className="card p-6 grid sm:grid-cols-2 lg:grid-cols-4 gap-3">
              <h3 className="sm:col-span-2 lg:col-span-4 font-display font-bold flex items-center gap-2"><Plus className="h-4 w-4 text-indigo-600" /> Add New Career</h3>
              <input required className="input-field" placeholder="Career title" value={newCareer.title} onChange={(e) => setNewCareer({ ...newCareer, title: e.target.value })} />
              <input required className="input-field" placeholder="Category" value={newCareer.category} onChange={(e) => setNewCareer({ ...newCareer, category: e.target.value })} />
              <input required type="number" className="input-field" placeholder="Min Salary" value={newCareer.salary_min} onChange={(e) => setNewCareer({ ...newCareer, salary_min: e.target.value })} />
              <input required type="number" className="input-field" placeholder="Max Salary" value={newCareer.salary_max} onChange={(e) => setNewCareer({ ...newCareer, salary_max: e.target.value })} />
              <input required className="input-field sm:col-span-2" placeholder="Short description (min 10 chars)" value={newCareer.short_description} onChange={(e) => setNewCareer({ ...newCareer, short_description: e.target.value })} />
              <input required className="input-field sm:col-span-2" placeholder="Full description (min 20 chars)" value={newCareer.description} onChange={(e) => setNewCareer({ ...newCareer, description: e.target.value })} />
              <button type="submit" className="btn-primary sm:col-span-2 lg:col-span-1">Add Career</button>
            </form>

            <div className="card overflow-x-auto">
              <table className="w-full text-sm">
                <thead className="bg-slate-50 dark:bg-slate-800/60 text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-5 py-3 text-left">Title</th>
                    <th className="px-5 py-3 text-left">Category</th>
                    <th className="px-5 py-3 text-left">Salary</th>
                    <th className="px-5 py-3 text-left">Growth</th>
                    <th className="px-5 py-3 text-right">Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                  {careers.map((c) => (
                    <tr key={c.id}>
                      <td className="px-5 py-3 font-semibold">{c.title}</td>
                      <td className="px-5 py-3 text-slate-500">{c.category}</td>
                      <td className="px-5 py-3">{formatSalary(c.salary_min, c.salary_max)}</td>
                      <td className="px-5 py-3">{c.growth_outlook}</td>
                      <td className="px-5 py-3 text-right">
                        <button onClick={() => deleteCareer(c.id)} className="text-rose-500 hover:text-rose-700"><Trash2 className="h-4 w-4 inline" /></button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* COURSES */}
        {tab === 'courses' && (
          <div className="space-y-6">
            <form onSubmit={addCourse} className="card p-6 grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
              <h3 className="sm:col-span-2 lg:col-span-3 font-display font-bold flex items-center gap-2"><Plus className="h-4 w-4 text-indigo-600" /> Add Verified Course</h3>
              <input required className="input-field" placeholder="Course title" value={newCourse.title} onChange={(e) => setNewCourse({ ...newCourse, title: e.target.value })} />
              <input required className="input-field" placeholder="Platform" value={newCourse.platform} onChange={(e) => setNewCourse({ ...newCourse, platform: e.target.value })} />
              <input required type="url" className="input-field" placeholder="https://official-url..." value={newCourse.url} onChange={(e) => setNewCourse({ ...newCourse, url: e.target.value })} />
              <input required className="input-field sm:col-span-2" placeholder="Description (min 10 chars)" value={newCourse.description} onChange={(e) => setNewCourse({ ...newCourse, description: e.target.value })} />
              <button type="submit" className="btn-primary">Add Course</button>
            </form>

            <div className="card overflow-x-auto">
              <table className="w-full text-sm">
                <thead className="bg-slate-50 dark:bg-slate-800/60 text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-5 py-3 text-left">Title</th>
                    <th className="px-5 py-3 text-left">Platform</th>
                    <th className="px-5 py-3 text-left">Level</th>
                    <th className="px-5 py-3 text-left">Duration</th>
                    <th className="px-5 py-3 text-right">Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                  {courses.map((c) => (
                    <tr key={c.id}>
                      <td className="px-5 py-3 font-semibold">{c.title}</td>
                      <td className="px-5 py-3 text-slate-500">{c.platform}</td>
                      <td className="px-5 py-3">{c.difficulty}</td>
                      <td className="px-5 py-3">{c.duration}</td>
                      <td className="px-5 py-3 text-right">
                        <button onClick={() => deleteCourse(c.id)} className="text-rose-500 hover:text-rose-700"><Trash2 className="h-4 w-4 inline" /></button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* QUESTIONS */}
        {tab === 'questions' && (
          <div className="card overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-slate-50 dark:bg-slate-800/60 text-xs uppercase text-slate-500">
                <tr>
                  <th className="px-5 py-3 text-left">#</th>
                  <th className="px-5 py-3 text-left">Question</th>
                  <th className="px-5 py-3 text-left">Dimension</th>
                  <th className="px-5 py-3 text-right">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {questions.map((q) => (
                  <tr key={q.id}>
                    <td className="px-5 py-3 font-bold text-slate-400">{q.display_order}</td>
                    <td className="px-5 py-3">{q.question_text}</td>
                    <td className="px-5 py-3"><span className="badge-gradient capitalize">{q.dimension.replace(/_/g, ' ')}</span></td>
                    <td className="px-5 py-3 text-right">
                      <button onClick={() => deleteQuestion(q.id)} className="text-rose-500 hover:text-rose-700"><Trash2 className="h-4 w-4 inline" /></button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </DashboardLayout>
  );
}
