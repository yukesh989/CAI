import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { User, Mail, Lock, ArrowRight, CheckCircle2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../hooks/useToast';
import Logo from '../components/Logo';

export default function RegisterPage() {
  const { register } = useAuth();
  const { success, error } = useToast();
  const navigate = useNavigate();

  const [form, setForm] = useState({ full_name: '', email: '', password: '', confirmPassword: '' });
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (form.password.length < 6) {
      error('Password must be at least 6 characters.');
      return;
    }
    if (form.password !== form.confirmPassword) {
      error('Passwords do not match.');
      return;
    }
    setSubmitting(true);
    try {
      await register(form.full_name, form.email, form.password);
      success('Account created! Let’s complete your profile.');
      navigate('/profile');
    } catch (err) {
      error(err.message || 'Registration failed');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen grid lg:grid-cols-2 bg-slate-50 dark:bg-slate-950">
      <div className="hidden lg:flex flex-col justify-between p-12 bg-gradient-to-br from-purple-700 via-indigo-700 to-blue-600 text-white relative overflow-hidden">
        <div className="absolute top-12 -left-20 h-80 w-80 rounded-full bg-white/10 blur-3xl" />
        <Link to="/" className="relative z-10"><Logo light /></Link>

        <div className="relative z-10 space-y-6 max-w-md">
          <h2 className="font-display text-4xl font-extrabold leading-tight">
            Start building your AI-guided career roadmap today.
          </h2>
          <ul className="space-y-3 text-indigo-100 text-sm">
            {[
              'Free 25-question career & personality assessment',
              'Weighted ML matching across 16+ modern careers',
              'Detailed skill gap analysis & verified courses',
              'Interactive 8-step roadmaps & AI chatbot advisor',
            ].map((item) => (
              <li key={item} className="flex items-center gap-2.5">
                <CheckCircle2 className="h-5 w-5 text-emerald-300 shrink-0" />
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </div>

        <p className="relative z-10 text-xs text-indigo-200">Trusted by ambitious college students & graduates.</p>
      </div>

      <div className="flex items-center justify-center p-6 sm:p-10">
        <div className="w-full max-w-md space-y-7 animate-slide-up">
          <div className="lg:hidden flex justify-center">
            <Link to="/"><Logo /></Link>
          </div>
          <div className="text-center lg:text-left">
            <h1 className="font-display text-3xl font-extrabold text-slate-900 dark:text-white">Create Account</h1>
            <p className="mt-1.5 text-sm text-slate-500 dark:text-slate-400">
              Join CareerPath AI in seconds and discover your ideal career.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="card p-6 sm:p-8 space-y-4">
            <div>
              <label className="block text-sm font-medium mb-1.5">Full Name</label>
              <div className="relative">
                <User className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                <input
                  required
                  className="input-field pl-10"
                  placeholder="Enter your full name"
                  value={form.full_name}
                  onChange={(e) => setForm({ ...form, full_name: e.target.value })}
                />
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium mb-1.5">Email Address</label>
              <div className="relative">
                <Mail className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                <input
                  type="email"
                  required
                  className="input-field pl-10"
                  placeholder="you@university.edu"
                  value={form.email}
                  onChange={(e) => setForm({ ...form, email: e.target.value })}
                />
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium mb-1.5">Password</label>
              <div className="relative">
                <Lock className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                <input
                  type="password"
                  required
                  minLength={6}
                  className="input-field pl-10"
                  placeholder="Min. 6 characters"
                  value={form.password}
                  onChange={(e) => setForm({ ...form, password: e.target.value })}
                />
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium mb-1.5">Confirm Password</label>
              <div className="relative">
                <Lock className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                <input
                  type="password"
                  required
                  className="input-field pl-10"
                  placeholder="Re-enter your password"
                  value={form.confirmPassword}
                  onChange={(e) => setForm({ ...form, confirmPassword: e.target.value })}
                />
              </div>
            </div>

            <button type="submit" disabled={submitting} className="btn-primary w-full py-3 mt-2">
              <span>{submitting ? 'Creating account...' : 'Create Free Account'}</span>
              <ArrowRight className="h-4 w-4" />
            </button>
          </form>

          <p className="text-center text-sm text-slate-600 dark:text-slate-400">
            Already have an account?{' '}
            <Link to="/login" className="font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
