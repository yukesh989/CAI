import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { Mail, ArrowLeft, KeyRound, Copy } from 'lucide-react';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';
import Logo from '../components/Logo';

export default function ForgotPasswordPage() {
  const { success, error } = useToast();
  const [email, setEmail] = useState('');
  const [loading, setLoading] = useState(false);
  const [resetToken, setResetToken] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await api.post('/auth/forgot-password', { email });
      success(res.message);
      if (res.reset_token) {
        setResetToken(res.reset_token);
      }
    } catch (err) {
      error(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-50 via-indigo-50/50 to-purple-50/50 dark:from-slate-950 dark:via-indigo-950/20 dark:to-purple-950/20 p-6">
      <div className="w-full max-w-md space-y-6 animate-slide-up">
        <div className="flex justify-center"><Link to="/"><Logo /></Link></div>
        <div className="card p-6 sm:p-8 space-y-5">
          <div className="text-center">
            <div className="mx-auto mb-3 h-12 w-12 rounded-2xl bg-indigo-100 dark:bg-indigo-500/15 text-indigo-600 dark:text-indigo-400 flex items-center justify-center">
              <KeyRound className="h-6 w-6" />
            </div>
            <h1 className="font-display text-2xl font-bold">Forgot Password?</h1>
            <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
              Enter your registered email to generate a password reset token.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="relative">
              <Mail className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
              <input
                type="email"
                required
                className="input-field pl-10"
                placeholder="you@example.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
              />
            </div>
            <button type="submit" disabled={loading} className="btn-primary w-full py-2.5">
              {loading ? 'Generating...' : 'Send Reset Token'}
            </button>
          </form>

          {resetToken && (
            <div className="rounded-xl border border-emerald-200 dark:border-emerald-800 bg-emerald-50 dark:bg-emerald-950/40 p-4 space-y-2 text-sm">
              <p className="font-semibold text-emerald-800 dark:text-emerald-300">Demo Reset Token Generated</p>
              <div className="flex items-center gap-2">
                <code className="flex-1 truncate rounded bg-white dark:bg-slate-900 px-2.5 py-1.5 text-xs font-mono border border-emerald-200 dark:border-emerald-700">
                  {resetToken}
                </code>
                <button
                  onClick={() => {
                    navigator.clipboard.writeText(resetToken);
                    success('Token copied!');
                  }}
                  className="p-2 rounded-lg hover:bg-emerald-100 dark:hover:bg-emerald-900"
                >
                  <Copy className="h-4 w-4" />
                </button>
              </div>
              <Link to={`/reset-password?token=${encodeURIComponent(resetToken)}`} className="btn-primary w-full mt-2 py-2 text-xs">
                Proceed to Reset Password
              </Link>
            </div>
          )}

          <div className="text-center">
            <Link to="/login" className="inline-flex items-center gap-1.5 text-sm font-medium text-indigo-600 dark:text-indigo-400 hover:underline">
              <ArrowLeft className="h-4 w-4" /> Back to Login
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
