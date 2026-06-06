import React, { useEffect, useRef, useState } from 'react';
import { jarvisService, JarvisStatus } from '../services/jarvisService.ts';

interface Msg { role: 'user' | 'jarvis'; text: string; }

export const Jarvis: React.FC = () => {
  const [status, setStatus] = useState<JarvisStatus | null>(null);
  const [online, setOnline] = useState<boolean | null>(null);
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState<Msg[]>([]);
  const [loading, setLoading] = useState(false);
  const endRef = useRef<HTMLDivElement>(null);

  const refresh = async () => {
    try {
      await jarvisService.health();
      setOnline(true);
      setStatus(await jarvisService.status());
    } catch {
      setOnline(false);
    }
  };

  useEffect(() => {
    refresh();
    const id = setInterval(refresh, 10000);
    return () => clearInterval(id);
  }, []);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const send = async () => {
    const text = input.trim();
    if (!text || loading) return;
    setMessages((m) => [...m, { role: 'user', text }]);
    setInput('');
    setLoading(true);
    try {
      const res = await jarvisService.ask(text);
      setMessages((m) => [...m, { role: 'jarvis', text: res.result || '(sem resposta)' }]);
    } catch {
      setMessages((m) => [...m, { role: 'jarvis', text: '⚠️ Jarvis offline. Inicie o serviço no terminal.' }]);
    } finally {
      setLoading(false);
    }
  };

  const Badge: React.FC<{ ok: boolean; label: string }> = ({ ok, label }) => (
    <span className={`px-3 py-1 rounded-full text-xs font-bold ${ok ? 'bg-green-500/15 text-green-400' : 'bg-red-500/15 text-red-400'}`}>
      {label}: {ok ? 'on' : 'off'}
    </span>
  );

  return (
    <div className="p-4 md:p-8 max-w-4xl mx-auto">
      <div className="flex items-center gap-3 mb-6">
        <div className="size-12 bg-gradient-to-br from-primary to-[#9333ea] rounded-2xl flex items-center justify-center">
          <span className="material-symbols-outlined text-white text-2xl">smart_toy</span>
        </div>
        <div>
          <h1 className="text-2xl font-black text-white">JARVIS</h1>
          <p className="text-slate-400 text-sm">Seu assistente autônomo local</p>
        </div>
      </div>

      <div className="flex flex-wrap gap-2 mb-6">
        <Badge ok={!!online} label="serviço" />
        {status && <Badge ok={status.brain.ollama} label="ollama" />}
        {status && <Badge ok={status.brain.gemini} label="gemini" />}
        {status && (
          <span className="px-3 py-1 rounded-full text-xs font-bold bg-white/5 text-slate-300">
            memória: {status.memory_chunks} trechos
          </span>
        )}
      </div>

      <div className="bg-white/5 border border-border-dark rounded-2xl p-4 h-[50vh] overflow-y-auto custom-scrollbar mb-4 space-y-3">
        {messages.length === 0 && (
          <p className="text-slate-500 text-sm text-center mt-8">
            Peça algo ao Jarvis — ele pode ler arquivos, rodar tarefas, pesquisar e lembrar.
          </p>
        )}
        {messages.map((m, i) => (
          <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[80%] px-4 py-2.5 rounded-2xl text-sm whitespace-pre-wrap ${
              m.role === 'user' ? 'bg-primary text-white' : 'bg-white/10 text-slate-100'
            }`}>
              {m.text}
            </div>
          </div>
        ))}
        {loading && <p className="text-slate-500 text-sm">Jarvis pensando…</p>}
        <div ref={endRef} />
      </div>

      <div className="flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && send()}
          placeholder="Fale com o Jarvis…"
          className="flex-1 px-4 py-3 bg-white/5 border border-border-dark rounded-xl outline-none focus:ring-2 focus:ring-primary text-white text-sm"
        />
        <button
          onClick={send}
          disabled={loading}
          className="px-6 py-3 bg-primary text-white rounded-xl font-bold text-sm disabled:opacity-50 hover:scale-[1.02] active:scale-95 transition-all"
        >
          Enviar
        </button>
      </div>
    </div>
  );
};
