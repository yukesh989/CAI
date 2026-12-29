import React, { useEffect, useRef, useState } from 'react';
import { Send, Sparkles, Trash2, Bot, User, Info } from 'lucide-react';
import DashboardLayout from '../layouts/DashboardLayout';
import { api } from '../services/api';
import { useToast } from '../hooks/useToast';

const SUGGESTIONS = [
  'Which career fits me best right now?',
  'What skills should I learn next to close my gap?',
  'Give me a 4-week interview preparation plan.',
  'How do I build a standout student resume?',
  'Should I pursue a Master’s degree or get a job?',
];

export default function ChatbotPage() {
  const { success, error } = useToast();
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [sending, setSending] = useState(false);
  const [providerInfo, setProviderInfo] = useState({ llm_configured: false, active_provider: 'local-advisor' });
  const bottomRef = useRef(null);

  useEffect(() => {
    (async () => {
      try {
        const res = await api.get('/chat/history');
        setMessages(res.messages || []);
        setProviderInfo({
          llm_configured: res.llm_configured,
          active_provider: res.active_provider,
        });
      } catch (err) {
        error(err.message);
      }
    })();
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, sending]);

  const sendMessage = async (textOverride) => {
    const text = (textOverride ?? input).trim();
    if (!text || sending) return;
    setInput('');
    const tempUser = { id: `tmp-${Date.now()}`, role: 'user', message: text };
    setMessages((prev) => [...prev, tempUser]);
    setSending(true);
    try {
      const res = await api.post('/chat', { message: text });
      setMessages((prev) => [...prev, res]);
    } catch (err) {
      error(err.message);
    } finally {
      setSending(false);
    }
  };

  const clearChat = async () => {
    try {
      await api.del('/chat/history');
      setMessages([]);
      success('Chat history cleared.');
    } catch (err) {
      error(err.message);
    }
  };

  const renderFormatted = (text) => {
    return text.split('\n').map((line, i) => {
      const parts = line.split(/(\*\*.*?\*\*)/g).map((seg, j) =>
        seg.startsWith('**') && seg.endsWith('**') ? (
          <strong key={j} className="font-semibold">{seg.slice(2, -2)}</strong>
        ) : (
          <span key={j}>{seg}</span>
        )
      );
      return <p key={i} className={line === '' ? 'h-2' : 'leading-relaxed'}>{parts}</p>;
    });
  };

  return (
    <DashboardLayout
      title="AI Career Advisor Chatbot"
      subtitle="Ask anything about careers, skills, resumes, interviews, higher education & courses"
    >
      <div className="max-w-4xl mx-auto flex flex-col h-[calc(100vh-12rem)] min-h-[540px] card overflow-hidden">
        {/* Top bar */}
        <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 dark:border-slate-800 px-5 py-3.5 bg-slate-50/70 dark:bg-slate-800/40">
          <div className="flex items-center gap-3">
            <div className="h-9 w-9 rounded-xl bg-gradient-to-br from-blue-600 to-purple-600 flex items-center justify-center text-white shadow">
              <Bot className="h-5 w-5" />
            </div>
            <div>
              <p className="font-display font-bold text-sm">CareerPath AI Advisor</p>
              <p className="text-[11px] text-slate-500 dark:text-slate-400">
                Engine: <span className="font-semibold text-indigo-600 dark:text-indigo-400">{providerInfo.active_provider}</span>
              </p>
            </div>
          </div>
          {messages.length > 0 && (
            <button onClick={clearChat} className="inline-flex items-center gap-1.5 text-xs font-semibold text-rose-600 dark:text-rose-400 hover:underline">
              <Trash2 className="h-3.5 w-3.5" /> Clear History
            </button>
          )}
        </div>

        {!providerInfo.llm_configured && (
          <div className="flex items-center gap-2 bg-indigo-50/80 dark:bg-indigo-950/30 border-b border-indigo-100 dark:border-indigo-900 px-5 py-2 text-[11px] text-indigo-700 dark:text-indigo-300">
            <Info className="h-3.5 w-3.5 shrink-0" />
            <span>Running in personalized local advisory mode using your profile & ML matches. Add <code>GEMINI_API_KEY</code> or <code>OPENAI_API_KEY</code> in <code>.env</code> for live LLM generation.</span>
          </div>
        )}

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-5 space-y-4">
          {messages.length === 0 ? (
            <div className="h-full flex flex-col items-center justify-center text-center space-y-5 px-4">
              <div className="h-14 w-14 rounded-2xl bg-gradient-to-br from-blue-600 via-indigo-600 to-purple-600 flex items-center justify-center text-white shadow-lg">
                <Sparkles className="h-7 w-7" />
              </div>
              <div className="space-y-1 max-w-md">
                <h3 className="font-display text-xl font-bold">How can I guide your career today?</h3>
                <p className="text-sm text-slate-500 dark:text-slate-400">
                  I already know your profile, skills, and top AI recommendations. Try one of these prompts:
                </p>
              </div>
              <div className="flex flex-wrap justify-center gap-2 max-w-2xl">
                {SUGGESTIONS.map((s) => (
                  <button
                    key={s}
                    onClick={() => sendMessage(s)}
                    className="rounded-xl border border-indigo-200/80 dark:border-indigo-500/30 bg-indigo-50/60 dark:bg-indigo-500/10 px-3.5 py-2 text-xs font-medium text-indigo-700 dark:text-indigo-300 hover:bg-indigo-100 dark:hover:bg-indigo-500/20 transition"
                  >
                    {s}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            messages.map((m) => (
              <div key={m.id} className={`flex gap-3 ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                {m.role === 'assistant' && (
                  <div className="h-8 w-8 shrink-0 rounded-lg bg-gradient-to-br from-blue-600 to-purple-600 flex items-center justify-center text-white mt-1">
                    <Bot className="h-4 w-4" />
                  </div>
                )}
                <div
                  className={`max-w-[82%] rounded-2xl px-4 py-3 text-sm space-y-1 ${
                    m.role === 'user'
                      ? 'bg-gradient-to-r from-blue-600 to-indigo-600 text-white rounded-br-sm'
                      : 'bg-slate-100 dark:bg-slate-800 text-slate-800 dark:text-slate-100 rounded-bl-sm'
                  }`}
                >
                  {renderFormatted(m.message)}
                </div>
                {m.role === 'user' && (
                  <div className="h-8 w-8 shrink-0 rounded-lg bg-slate-200 dark:bg-slate-700 flex items-center justify-center mt-1">
                    <User className="h-4 w-4" />
                  </div>
                )}
              </div>
            ))
          )}
          {sending && (
            <div className="flex gap-3 items-center">
              <div className="h-8 w-8 rounded-lg bg-gradient-to-br from-blue-600 to-purple-600 flex items-center justify-center text-white">
                <Bot className="h-4 w-4" />
              </div>
              <div className="rounded-2xl bg-slate-100 dark:bg-slate-800 px-4 py-3 flex gap-1.5">
                <span className="h-2 w-2 rounded-full bg-indigo-500 animate-bounce" />
                <span className="h-2 w-2 rounded-full bg-indigo-500 animate-bounce [animation-delay:0.15s]" />
                <span className="h-2 w-2 rounded-full bg-indigo-500 animate-bounce [animation-delay:0.3s]" />
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </div>

        {/* Input */}
        <form
          onSubmit={(e) => { e.preventDefault(); sendMessage(); }}
          className="border-t border-slate-200 dark:border-slate-800 p-4 flex gap-2.5 bg-white dark:bg-slate-900"
        >
          <input
            className="input-field flex-1"
            placeholder="Ask about career choices, interview tips, resume advice, or courses..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            disabled={sending}
          />
          <button type="submit" disabled={!input.trim() || sending} className="btn-primary px-5">
            <Send className="h-4 w-4" />
          </button>
        </form>
      </div>
    </DashboardLayout>
  );
}
