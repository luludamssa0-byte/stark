
import React from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend } from 'recharts';
import { useLanguage } from '../LanguageContext.tsx';

const volumeData = [
  { date: '12 OCT', volume: 2000, avg: 2200 },
  { date: '14 OCT', volume: 1800, avg: 2250 },
  { date: '16 OCT', volume: 3500, avg: 2400 },
  { date: '18 OCT', volume: 4800, avg: 2600 },
  { date: '21 OCT', volume: 6420, avg: 2800 },
  { date: '23 OCT', volume: 7800, avg: 3100 },
  { date: '26 OCT', volume: 6900, avg: 3300 },
];

const ProgressRing = ({ progress }: { progress: number }) => {
  const radius = 65; 
  const stroke = 10;
  const normalizedRadius = radius - stroke * 2;
  const circumference = normalizedRadius * 2 * Math.PI;
  const strokeDashoffset = circumference - (progress / 100) * circumference;

  return (
    <div className="relative flex items-center justify-center shrink-0">
      <svg height={radius * 2} width={radius * 2} className="transform -rotate-90 drop-shadow-[0_0_8px_rgba(119,52,218,0.3)]">
        <circle
          stroke="rgba(119, 52, 218, 0.1)"
          fill="transparent"
          strokeWidth={stroke}
          r={normalizedRadius}
          cx={radius}
          cy={radius}
        />
        <circle
          stroke="#7734da"
          fill="transparent"
          strokeWidth={stroke}
          strokeDasharray={circumference + ' ' + circumference}
          style={{ strokeDashoffset }}
          strokeLinecap="round"
          r={normalizedRadius}
          cx={radius}
          cy={radius}
          className="transition-all duration-1000 ease-out"
        />
      </svg>
      <div className="absolute flex flex-col items-center">
        <span className="text-2xl font-black text-white leading-none">{progress}%</span>
        <span className="text-[8px] uppercase tracking-widest text-slate-500 font-bold mt-1">Status</span>
      </div>
    </div>
  );
};

export const AdvancedAnalytics: React.FC = () => {
  const { t } = useLanguage();

  const muscleGroupData = [
    { name: t('chest'), value: 400 },
    { name: t('back'), value: 300 },
    { name: t('legs'), value: 350 },
    { name: t('shoulders'), value: 200 },
    { name: t('arms'), value: 150 },
  ];

  const COLORS = ['#7734da', '#00d4ff', '#ff9f43', '#28C951', '#ff4343'];

  // Change this to [] to test the empty state
  const historyData = [
    { id: 1, name: "Microcycle 13", date: "Sep 28 - Oct 11", tonnage: "38,200 kg" },
    { id: 2, name: "Microcycle 12", date: "Sep 14 - Sep 27", tonnage: "35,100 kg" },
  ];

  return (
    <div className="p-4 md:p-6 lg:p-8 max-w-[1600px] mx-auto w-full space-y-6 md:space-y-8 animate-in fade-in duration-700">
      {/* Header Section */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-end gap-4">
        <div className="space-y-1">
          <h1 className="text-3xl md:text-4xl lg:text-5xl font-black text-white tracking-tighter leading-none">
            {t('advAnalyticsTitle')}
          </h1>
          <p className="text-slate-400 text-sm md:text-lg font-medium">
            {t('microcyclePerf')}
          </p>
        </div>
        <div className="flex items-center gap-2 w-full sm:w-auto">
          <button className="flex-1 sm:flex-none flex items-center justify-center gap-2 px-3 py-2 bg-surface-dark border border-border-dark rounded-xl text-xs font-bold text-slate-300 hover:text-white transition-all whitespace-nowrap">
            <span className="material-symbols-outlined text-[16px]">calendar_today</span>
            Oct 12 - Oct 26
          </button>
          <button className="flex-1 sm:flex-none flex items-center justify-center gap-2 px-4 py-2 bg-surface-dark border border-border-dark rounded-xl text-xs font-bold text-slate-300 hover:bg-white/5 transition-all">
            <span className="material-symbols-outlined text-[16px]">download</span>
            {t('export')}
          </button>
        </div>
      </div>

      {/* Top Grid: Microcycle + Stats */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-5 xl:col-span-4 bg-surface-dark border border-border-dark rounded-3xl p-6 md:p-8 flex flex-col sm:flex-row items-center gap-6 md:gap-8 relative overflow-hidden group">
          <div className="absolute -top-2 -right-2 p-4 opacity-5 group-hover:opacity-10 transition-opacity">
            <span className="material-symbols-outlined text-8xl">cycle</span>
          </div>
          <ProgressRing progress={75} />
          <div className="flex-1 space-y-4 w-full text-center sm:text-left">
            <div className="space-y-0.5">
              <p className="text-[10px] font-black text-primary uppercase tracking-[0.2em]">{t('activeMicrocycle')}</p>
              <h3 className="text-xl md:text-2xl font-bold text-white">Microcycle Phase 4</h3>
            </div>
            <div className="grid grid-cols-2 gap-2 sm:gap-4">
              <div className="bg-white/5 rounded-2xl p-3 border border-white/5">
                <p className="text-[9px] font-bold text-slate-500 uppercase tracking-wider">{t('completed')}</p>
                <p className="text-lg font-black text-white">68<span className="text-slate-500 text-xs font-medium ml-1">/90</span></p>
              </div>
              <div className="bg-white/5 rounded-2xl p-3 border border-white/5">
                <p className="text-[9px] font-bold text-slate-500 uppercase tracking-wider">{t('remaining')}</p>
                <p className="text-lg font-black text-white">22</p>
              </div>
            </div>
            <button className="w-full py-2 bg-primary/10 border border-primary/30 text-primary text-[10px] font-black uppercase tracking-widest rounded-xl hover:bg-primary hover:text-white transition-all">
              {t('viewBreakdown')}
            </button>
          </div>
        </div>

        <div className="lg:col-span-7 xl:col-span-8 grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4 md:gap-6">
          {[
            { label: t('weeklyTonnage'), value: '42,450 kg', change: '+12.4%', icon: 'fitness_center' },
            { label: t('avgIntensity'), value: '84.5 kg/set', change: '+3.2%', icon: 'bolt' },
            { label: t('currentRank'), value: 'Silver II', change: '+1 Level', icon: 'military_tech' },
          ].map((stat, i) => (
            <div key={i} className="bg-surface-dark border border-border-dark rounded-3xl p-6 flex flex-col justify-between group hover:border-primary/50 transition-all min-h-[160px]">
              <div className="flex justify-between items-start">
                <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest max-w-[80px] leading-tight">
                  {stat.label}
                </p>
                <span className="material-symbols-outlined text-slate-600 text-[20px] group-hover:text-primary transition-colors">{stat.icon}</span>
              </div>
              <div>
                <h4 className="text-2xl md:text-3xl font-black text-white tracking-tight">{stat.value}</h4>
                <p className="text-[11px] font-bold text-green-500 flex items-center gap-1 mt-1">
                  <span className="material-symbols-outlined text-[14px]">trending_up</span>
                  {stat.change}
                </p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Volume Trend Chart Card */}
      <div className="bg-surface-dark border border-border-dark rounded-3xl p-4 md:p-8 shadow-2xl relative overflow-hidden">
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6 md:mb-10">
          <div className="space-y-1">
            <h3 className="text-xl md:text-2xl font-bold text-white">{t('dailyVolume')}</h3>
            <p className="text-xs md:text-sm text-slate-500">{t('volumeTrendDesc')}</p>
          </div>
          <div className="flex items-center gap-4 md:gap-6 bg-black/20 p-2 rounded-xl border border-white/5">
            <div className="flex items-center gap-2">
              <div className="size-2 rounded-full bg-primary shadow-[0_0_8px_rgba(119,52,218,0.6)]"></div>
              <span className="text-[9px] font-bold uppercase tracking-widest text-slate-400">{t('volume')}</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-3 h-[2px] bg-slate-500 border-t border-dashed border-slate-300"></div>
              <span className="text-[9px] font-bold uppercase tracking-widest text-slate-400">{t('average')}</span>
            </div>
          </div>
        </div>

        <div className="h-[280px] md:h-[380px] lg:h-[450px] w-full mt-2">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={volumeData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
              <defs>
                <linearGradient id="colorVolumeAdv" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#7734da" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#7734da" stopOpacity={0}/>
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#2d2638" vertical={false} opacity={0.3} />
              <XAxis 
                dataKey="date" 
                stroke="#474747" 
                fontSize={9} 
                tickLine={false} 
                axisLine={false} 
                tick={{ fill: '#6b7280', fontWeight: 700 }}
                dy={10}
              />
              <YAxis hide />
              <Tooltip 
                cursor={{ stroke: '#7734da', strokeWidth: 1 }}
                content={({ active, payload }) => {
                  if (active && payload && payload.length) {
                    return (
                      <div className="bg-modal-bg border border-primary/40 p-3 rounded-xl shadow-2xl">
                        <p className="text-[9px] font-black text-slate-500 uppercase mb-1">{payload[0].payload.date}</p>
                        <p className="text-lg font-black text-white">{payload[0].value?.toLocaleString()} kg</p>
                        <p className="text-[10px] font-bold text-green-500 flex items-center gap-1">
                          <span className="material-symbols-outlined text-[12px]">trending_up</span>
                          +14% <span className="text-slate-500 font-normal">{t('vsAvg')}</span>
                        </p>
                      </div>
                    );
                  }
                  return null;
                }}
              />
              <Area 
                type="monotone" 
                dataKey="volume" 
                stroke="#7734da" 
                strokeWidth={3} 
                fillOpacity={1} 
                fill="url(#colorVolumeAdv)" 
                animationDuration={1500}
                activeDot={{ r: 6, fill: '#7734da', stroke: '#fff', strokeWidth: 2 }}
              />
              <Area 
                type="monotone" 
                dataKey="avg" 
                stroke="#4a4a4a" 
                strokeWidth={1.5} 
                strokeDasharray="4 4"
                fill="transparent"
                animationDuration={2000}
              />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>
      
      {/* Footer Grid: Muscle Group & History */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 pb-4">
        {/* Volume by Muscle Group */}
        <div className="bg-surface-dark border border-border-dark rounded-3xl p-6 min-h-[400px] flex flex-col shadow-xl">
          <div className="flex items-center gap-3 mb-6">
            <span className="material-symbols-outlined text-primary">pie_chart</span>
            <h3 className="text-xl font-bold text-white">{t('volumeMuscleGroup')}</h3>
          </div>
          
          <div className="flex-1 min-h-[250px] w-full">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={muscleGroupData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  paddingAngle={5}
                  dataKey="value"
                  animationDuration={1500}
                >
                  {muscleGroupData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} stroke="rgba(0,0,0,0.2)" />
                  ))}
                </Pie>
                <Tooltip 
                  contentStyle={{ backgroundColor: '#181220', border: '1px solid #2d2638', borderRadius: '12px', color: '#fff' }}
                />
                <Legend iconType="circle" wrapperStyle={{ fontSize: '12px', fontWeight: 'bold', paddingTop: '20px' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Microcycle History */}
        <div className="bg-surface-dark border border-border-dark rounded-3xl p-6 min-h-[400px] flex flex-col shadow-xl">
          <div className="flex items-center gap-3 mb-6">
            <span className="material-symbols-outlined text-primary">history</span>
            <h3 className="text-xl font-bold text-white">{t('microcycleHistory')}</h3>
          </div>

          <div className="flex-1 space-y-4">
            {historyData.length > 0 ? (
              historyData.map(item => (
                <div key={item.id} className="p-4 rounded-2xl bg-white/5 border border-white/5 flex items-center justify-between hover:border-primary/30 transition-all cursor-pointer group">
                  <div>
                    <h4 className="font-bold text-white group-hover:text-primary transition-colors">{item.name}</h4>
                    <p className="text-xs text-slate-500">{item.date}</p>
                  </div>
                  <div className="text-right">
                    <p className="font-black text-white">{item.tonnage}</p>
                    <p className="text-[10px] font-bold text-primary uppercase tracking-widest">Tonnage</p>
                  </div>
                </div>
              ))
            ) : (
              <div className="h-full flex flex-col items-center justify-center text-center space-y-4 opacity-60 py-12">
                <div className="size-20 rounded-full bg-white/5 flex items-center justify-center">
                  <span className="material-symbols-outlined text-4xl text-slate-700">folder_off</span>
                </div>
                <div>
                  <p className="text-white font-bold">{t('noMicrocyclesFound')}</p>
                  <p className="text-slate-500 text-xs max-w-[200px] mx-auto">{t('insufficientVolume')}</p>
                </div>
              </div>
            )}
          </div>
          
          {historyData.length > 0 && (
            <button className="mt-4 py-3 w-full bg-white/5 border border-white/10 rounded-xl text-xs font-bold text-slate-400 hover:text-white transition-all">
              {t('viewHistory')}
            </button>
          )}
        </div>
      </div>
    </div>
  );
};
