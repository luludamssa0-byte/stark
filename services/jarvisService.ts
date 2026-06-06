// Cliente do backend local do JARVIS (jarvis/api/server.py).
const JARVIS_API = (import.meta as any).env?.VITE_JARVIS_API || 'http://127.0.0.1:8765';

export interface JarvisStatus {
  brain: { mode: string; ollama: boolean; gemini: boolean };
  memory_chunks: number;
  tasks: any[];
}

async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${JARVIS_API}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  });
  if (!res.ok) throw new Error(`Jarvis API ${res.status}`);
  return res.json() as Promise<T>;
}

export const jarvisService = {
  health: () => api<{ ok: boolean }>('/health'),
  status: () => api<JarvisStatus>('/status'),
  ask: (message: string) =>
    api<{ status: string; result: string }>('/ask', {
      method: 'POST',
      body: JSON.stringify({ message }),
    }),
  addTask: (title: string, prompt: string) =>
    api<{ id: number }>('/tasks', {
      method: 'POST',
      body: JSON.stringify({ title, prompt }),
    }),
  listTasks: () => api<{ tasks: any[] }>('/tasks'),
  searchMemory: (q: string) =>
    api<{ results: any[] }>(`/memory/search?q=${encodeURIComponent(q)}`),
};
