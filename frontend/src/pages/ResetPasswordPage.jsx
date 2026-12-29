import React, { useState } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { Lock, KeyRound, ArrowLeft } from 'lucide-react';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';
import Logo from '../components/Logo';

export default function ResetPasswordPage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const { success, error } = useToast();

  const [token, setToken] = useState(params.get('token') || '');
  const [newPassword, setNewPassword] = useState('');
  const [confirm, setConfirm] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (newPassword !== confirm) {
      error('Passwords do not match.');
      return;
    }
    setLoading(true);
    try {
      const res = await api.post('/auth/reset-password', { token, new_password: newPassword });
      success(res.message);
      navigate('/login');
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
            <h1 className="font-display text-2xl font-bold">Set New Password</h1>
            <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
              Enter your reset token and choose a strong new password.
            </p>
          </div>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="relative">
              <KeyRound className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
              <input required className="input-field pl-10" placeholder="Reset token" value={token} onChange={(e) => setToken(e.target.value)} />
            </div>
            <div className="relative">
              <Lock className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
              <input type="password" required minLength={6} className="input-field pl-10" placeholder="New password (min 6 chars)" value={newPassword} onChange={(e) => setNewPassword(e.target.value)} />
            </div>
            <div className="relative">
              <Lock className="absolute left-3.5 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
              <input type="password" required className="input-field pl-10" placeholder="Confirm new password" value={confirm} onChange={(e) => setConfirm(e.target.value)} />
            </div>
            <button type="submit" disabled={loading} className="btn-primary w-full py-2.5">
              {loading ? 'Updating...' : 'Reset Password'}
            </button>
          </form>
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
