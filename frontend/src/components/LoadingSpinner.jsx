import React from 'react';

export default function LoadingSpinner({ label = 'Loading...', size = 'md' }) {
  const sz = size === 'sm' ? 'h-5 w-5 border-2' : size === 'lg' ? 'h-12 w-12 border-4' : 'h-8 w-8 border-[3px]';
  return (
    <div className="flex flex-col items-center justify-center gap-3 py-8">
      <div className={`${sz} animate-spin rounded-full border-indigo-200 border-t-indigo-600 dark:border-slate-700 dark:border-t-indigo-400`} />
      {label && <p className="text-sm font-medium text-slate-500 dark:text-slate-400">{label}</p>}
    </div>
  );
}
