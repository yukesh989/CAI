import React from 'react';

const COLOR_MAP = {
  indigo: 'from-indigo-500 to-blue-600 shadow-indigo-500/25',
  purple: 'from-purple-500 to-violet-600 shadow-purple-500/25',
  blue: 'from-blue-500 to-cyan-500 shadow-blue-500/25',
  emerald: 'from-emerald-500 to-teal-600 shadow-emerald-500/25',
  amber: 'from-amber-500 to-orange-500 shadow-amber-500/25',
};

export default function StatCard({ title, value, subtitle, icon: Icon, color = 'indigo', badge }) {
  return (
    <div className="card p-5 hover:shadow-card hover:-translate-y-0.5">
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <p className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">{title}</p>
          <p className="mt-2 font-display text-2xl sm:text-3xl font-extrabold text-slate-900 dark:text-white truncate">{value}</p>
          {subtitle && (
            <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">{subtitle}</p>
          )}
        </div>
        {Icon && (
          <div className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br text-white shadow-md ${COLOR_MAP[color] || COLOR_MAP.indigo}`}>
            <Icon className="h-5 w-5" />
          </div>
        )}
      </div>
      {badge && <div className="mt-3">{badge}</div>}
    </div>
  );
}
