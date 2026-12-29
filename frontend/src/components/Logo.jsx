import React from 'react';
import { Sparkles } from 'lucide-react';

export default function Logo({ compact = false, light = false }) {
  return (
    <div className="inline-flex items-center gap-2.5 select-none">
      <div className="relative flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-blue-600 via-indigo-600 to-purple-600 shadow-md shadow-indigo-500/30">
        <Sparkles className="h-5 w-5 text-white" />
      </div>
      {!compact && (
        <div className="leading-none">
          <span className={`font-display text-lg font-extrabold tracking-tight ${light ? 'text-white' : 'text-slate-900 dark:text-white'}`}>
            CareerPath{' '}
            <span className={light ? 'text-indigo-200' : 'gradient-text'}>AI</span>
          </span>
        </div>
      )}
    </div>
  );
}
