
import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { getWorkoutInsights } from '../services/geminiService.ts';
import { INITIAL_LOGS } from '../constants.tsx';
import { useLanguage } from '../LanguageContext.tsx';

const data = [
  { name: 'Mon', volume: 4000 },
  { name: 'Tue', volume: 3000 },
  { name: 'Wed', volume: 5500 },
  { name: 'Thu', volume: 2780 },
  { name: 'Fri', volume: 6890 },
  { name: 'Sat', volume: 2390 },
  { name: 'Sun', volume: 3490 },
];

export const Dashboard: React.FC = () => {
  const { t, language } = useLanguage();
  const [insight, setInsight] = useState<string>(t('coachingAnalyzing'));
  const [loadingInsight, setLoadingInsight] = useState(true);

  useEffect(() => {
    const fetchInsight = async () => {
      setLoadingInsight(true);
      const res = await getWorkoutInsights(INITIAL_LOGS, language);
      setInsight(res);
      setLoadingInsight(false);
    };
    fetchInsight();
  }, [language]);

  return (
    <div className="p-4 md:p-8 max-w-7xl mx-auto w-full space-y-6 md:space-y-8 animate-in fade-in duration-500">
      <div className="flex flex-col xl:flex-row justify-between items-start xl:items-center gap-6">
        <div className="space-y-1">
          <h2 className="text-3xl md:text-4xl font-black text-white tracking-tight leading-tight">{t('dashboard')}</h2>
          <p className="text-sm md:text-base text-slate-400 max-w-xl">{t('volumeDesc')}</p>
        </div>
        <div className="w-full xl:w-auto bg-surface-dark border border-border-dark p-4 rounded-2xl flex items-center gap-4">
          <div className="shrink-0 size-12 rounded-xl bg-primary/10 flex items-center justify-center text-primary">
            <span className="material-symbols-outlined text-3xl">psychology</span>
          </div>
          <div className="min-w-0">
            <p className="text-[10px] font-bold text-primary uppercase tracking-widest">{t('aiInsightHeader')}</p>
            <p className={`text-xs md:text-sm text-slate-200 italic leading-snug line-clamp-2 ${loadingInsight ? 'animate-pulse' : ''}`}>
              {insight}
            </p>
          </div>
        </div>
      </div>

      {/* Stats Quick Overview */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {[
          { title: t('weeklyTonnage'), val: "42,850", unit: "kg", color: "text-white" },
          { title: t('setsLogged'), val: "124", unit: "", color: "text-white" },
          { title: t('prsHit'), val: "12", unit: "", color: "text-[#28C951]" },
        ].map((stat, i) => (
          <div key={i} className="bg-surface-dark border border-border-dark rounded-2xl p-6 flex flex-col gap-1 shadow-xl hover:border-primary/40 transition-all duration-300">
            <p className="text-xs font-bold text-primary uppercase tracking-widest">{stat.title}</p>
            <p className={`text-3xl font-black ${stat.color}`}>{stat.val} <span className="text-sm font-medium text-[#a89fb7]">{stat.unit}</span></p>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 md:gap-8">
        <div className="lg:col-span-2 p-4 md:p-6 rounded-2xl bg-surface-dark border border-border-dark shadow-xl min-h-[300px] md:min-h-[400px]">
          <div className="flex items-center gap-2 mb-6">
            <div className="size-2 rounded-full bg-primary animate-pulse"></div>
            <h4 className="font-bold text-sm uppercase tracking-widest text-slate-400">{t('dailyVolume')}</h4>
          </div>
          <div className="h-[250px] md:h-[300px] w-full">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data}>
                <defs>
                  <linearGradient id="colorVolume" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#7734da" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#7734da" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#2d2638" vertical={false} />
                <XAxis dataKey="name" stroke="#a89fb7" fontSize={10} tickLine={false} axisLine={false} />
                <YAxis stroke="#a89fb7" fontSize={10} tickLine={false} axisLine={false} />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#181220', border: '1px solid #2d2638', borderRadius: '12px', fontSize: '12px' }}
                  itemStyle={{ color: '#7734da' }}
                />
                <Area type="monotone" dataKey="volume" stroke="#7734da" strokeWidth={3} fillOpacity={1} fill="url(#colorVolume)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="p-6 rounded-2xl bg-surface-dark border border-border-dark flex flex-col gap-6 h-fit shadow-xl">
          <div className="flex items-center gap-3">
            <div className="size-10 rounded-lg bg-primary/10 flex items-center justify-center text-primary">
              <span className="material-symbols-outlined">edit_square</span>
            </div>
            <h4 className="font-bold text-lg text-white">{t('quickLog')}</h4>
          </div>
          <form className="space-y-5">
            <div>
              <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('exercise')}</label>
              <input 
                className="w-full bg-black border border-white/10 rounded-xl py-3 px-4 text-sm focus:ring-2 focus:ring-primary focus:bg-black transition-all outline-none text-white placeholder-slate-600" 
                placeholder="e.g. Barbell Bench Press" 
                type="text"
              />
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('weight')}</label>
                <input 
                  className="w-full bg-black border border-white/10 rounded-xl py-3 px-4 text-sm focus:ring-2 focus:ring-primary focus:bg-black transition-all outline-none text-white placeholder-slate-600" 
                  placeholder="0" 
                  type="number"
                />
              </div>
              <div>
                <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('reps')}</label>
                <input 
                  className="w-full bg-black border border-white/10 rounded-xl py-3 px-4 text-sm focus:ring-2 focus:ring-primary focus:bg-black transition-all outline-none text-white placeholder-slate-600" 
                  placeholder="0" 
                  type="number"
                />
              </div>
            </div>
            <button className="w-full py-3.5 bg-primary glass-glow hover:shadow-primary/50 text-white rounded-xl font-bold transition-all flex items-center justify-center gap-2 group active:scale-95" type="button">
              <span className="material-symbols-outlined text-sm group-hover:rotate-45 transition-transform">save</span>
              {t('recordSet')}
            </button>
          </form>
        </div>
      </div>

      <div className="rounded-2xl bg-surface-dark border border-border-dark overflow-hidden shadow-2xl">
        <div className="p-4 md:p-6 border-b border-border-dark flex flex-wrap justify-between items-center gap-4">
          <div className="flex items-center gap-3">
            <div className="size-8 rounded-lg bg-primary/10 flex items-center justify-center text-primary">
              <span className="material-symbols-outlined">history</span>
            </div>
            <h4 className="font-bold text-lg text-white">{t('recentActivity')}</h4>
          </div>
          <button className="text-xs md:text-sm font-bold text-primary hover:text-white transition-all bg-primary/10 px-4 py-2 rounded-lg hover:bg-primary uppercase tracking-wider">{t('viewHistory')}</button>
        </div>
        <div className="overflow-x-auto custom-scrollbar">
          <table className="w-full text-left min-w-[500px]">
            <thead>
              <tr className="bg-white/5 text-[10px] font-bold uppercase tracking-widest text-slate-500">
                <th className="px-6 py-4">{t('workoutSession')}</th>
                <th className="px-6 py-4 text-center">{t('volume')}</th>
                <th className="px-6 py-4 text-right">{t('date')}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-border-dark/50">
              {INITIAL_LOGS.map((log) => (
                <tr key={log.id} className="hover:bg-primary/5 cursor-pointer transition-all group">
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-3">
                      <div className="size-10 rounded-xl bg-primary/5 border border-primary/20 flex items-center justify-center text-primary group-hover:scale-105 group-hover:bg-primary group-hover:text-white transition-all duration-300">
                        <span className="material-symbols-outlined text-[20px]">fitness_center</span>
                      </div>
                      <div>
                        <p className="font-bold text-sm text-white group-hover:text-primary transition-colors">{log.workoutName}</p>
                        <p className="text-xs text-slate-500">{log.exercise}</p>
                      </div>
                    </div>
                  </td>
                  <td className="px-6 py-4 text-center">
                    <span className="font-mono text-sm text-white bg-white/5 px-3 py-1 rounded-lg border border-white/5">{log.tonnage} <span className="text-[10px] text-slate-500">kg</span></span>
                  </td>
                  <td className="px-6 py-4 text-right text-slate-400 text-sm font-medium">{log.date}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
