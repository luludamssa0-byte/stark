
import React from 'react';
import { useLanguage } from '../LanguageContext.tsx';
import { usePermissions } from '../PermissionsContext.tsx';

export const Settings: React.FC = () => {
  const { language, setLanguage, t } = useLanguage();
  const { cameraEnabled, micEnabled, toggleCamera, toggleMic } = usePermissions();

  const LanguageCard = ({ 
    id, 
    label, 
    flag, 
    active 
  }: { 
    id: 'en' | 'pt', 
    label: string, 
    flag: string, 
    active: boolean 
  }) => (
    <button
      onClick={() => setLanguage(id)}
      className={`flex-1 flex items-center justify-between p-5 rounded-xl border transition-all duration-300 group ${
        active 
          ? 'border-primary bg-primary/5 shadow-[0_0_15px_rgba(119,52,218,0.15)]' 
          : 'border-border-dark bg-transparent hover:border-white/20'
      }`}
    >
      <div className="flex items-center gap-4">
        <span className="text-2xl filter saturate-150 group-hover:scale-110 transition-transform">{flag}</span>
        <span className={`font-semibold tracking-wide ${active ? 'text-white' : 'text-slate-400 group-hover:text-slate-200'}`}>
          {label}
        </span>
      </div>
      {active && (
        <div className="size-6 rounded-full bg-primary flex items-center justify-center animate-in zoom-in duration-200">
          <span className="material-symbols-outlined text-white text-[16px] font-black">check</span>
        </div>
      )}
    </button>
  );

  const PermissionToggle = ({ 
    label, 
    description, 
    icon, 
    active, 
    onToggle 
  }: { 
    label: string, 
    description: string, 
    icon: string, 
    active: boolean, 
    onToggle: () => void 
  }) => (
    <button 
      onClick={onToggle}
      className={`w-full flex items-center justify-between p-6 rounded-2xl bg-white/5 border border-border-dark group transition-all duration-300 hover:border-primary/40 hover:bg-primary/5 active:scale-[0.98] text-left cursor-pointer`}
      aria-checked={active}
      role="switch"
    >
      <div className="flex items-center gap-6">
        <div className={`size-16 rounded-2xl flex items-center justify-center transition-all duration-500 ${active ? 'bg-primary/20 text-primary shadow-[0_0_20px_rgba(119,52,218,0.3)]' : 'bg-slate-800 text-slate-500'}`}>
          <span className="material-symbols-outlined text-3xl">{icon}</span>
        </div>
        <div className="flex flex-col">
          <h4 className="text-xl font-bold text-white tracking-tight leading-none mb-2">{label}</h4>
          <p className="text-sm text-slate-500 font-medium leading-relaxed max-w-[280px]">{description}</p>
        </div>
      </div>
      <div className="relative">
        <div 
          className={`relative w-16 h-9 rounded-full transition-all duration-500 p-1 flex items-center ${active ? 'bg-primary shadow-[0_0_15px_rgba(119,52,218,0.5)]' : 'bg-slate-700'}`}
        >
          <div className={`size-7 bg-white rounded-full shadow-xl transition-transform duration-500 transform ${active ? 'translate-x-7' : 'translate-x-0'}`} />
        </div>
      </div>
    </button>
  );

  return (
    <div className="p-4 md:p-8 max-w-5xl mx-auto w-full space-y-6 md:space-y-8 animate-in fade-in duration-500">
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 md:gap-8">
        
        <div className="p-6 md:p-8 rounded-3xl bg-surface-dark border border-border-dark shadow-2xl relative overflow-hidden flex flex-col min-h-[350px]">
          <div className="flex items-center gap-4 mb-8">
            <div className="size-10 rounded-lg bg-primary/10 flex items-center justify-center text-primary">
              <span className="material-symbols-outlined">translate</span>
            </div>
            <div>
              <h3 className="text-xl font-bold text-white leading-tight">{t('language')}</h3>
              <p className="text-sm text-slate-500">{t('languageDesc')}</p>
            </div>
          </div>

          <div className="flex flex-col gap-4 mt-auto">
            <LanguageCard 
              id="en" 
              label="English (US)" 
              flag="🇺🇸" 
              active={language === 'en'} 
            />
            <LanguageCard 
              id="pt" 
              label="Português (Brasil)" 
              flag="🇧🇷" 
              active={language === 'pt'} 
            />
          </div>
        </div>

        <div className="p-6 md:p-8 rounded-3xl bg-surface-dark border border-border-dark shadow-2xl relative overflow-hidden min-h-[350px]">
          <div className="flex items-center gap-4 mb-8">
            <div className="size-10 rounded-lg bg-primary/10 flex items-center justify-center text-primary">
              <span className="material-symbols-outlined">security</span>
            </div>
            <div>
              <h3 className="text-xl font-bold text-white leading-tight">{t('permissions')}</h3>
              <p className="text-sm text-slate-500">{t('permissionsDesc')}</p>
            </div>
          </div>

          <div className="space-y-6">
            <PermissionToggle 
              label={t('camera')} 
              description={t('cameraAccessDesc')} 
              icon="photo_camera" 
              active={cameraEnabled}
              onToggle={toggleCamera}
            />
            <PermissionToggle 
              label={t('microphone')} 
              description={t('micAccessDesc')} 
              icon="mic" 
              active={micEnabled}
              onToggle={toggleMic}
            />
          </div>
        </div>
      </div>

      <div className="p-6 md:p-8 rounded-3xl bg-surface-dark border border-border-dark shadow-2xl">
        <div className="flex items-center gap-6 mb-8 pb-8 border-b border-border-dark">
          <div className="relative group cursor-pointer">
            <div className="size-20 rounded-full overflow-hidden border-2 border-primary group-hover:brightness-75 transition-all">
              <img src="https://picsum.photos/seed/alex/200/200" alt="Profile" />
            </div>
            <div className="absolute bottom-0 right-0 p-1.5 bg-primary rounded-full text-white border-2 border-surface-dark">
              <span className="material-symbols-outlined text-[14px] block">edit</span>
            </div>
          </div>
          <div>
            <h3 className="text-2xl font-bold text-white leading-tight">{t('profileInfo')}</h3>
            <p className="text-sm text-slate-400">{t('profileDesc')}</p>
          </div>
        </div>
        
        <form className="space-y-8">
          <div className="grid grid-cols-1 md:grid-cols-6 gap-6">
            <div className="md:col-span-3">
              <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('displayName')}</label>
              <input className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all" type="text" defaultValue="Alex Rivera"/>
            </div>
            <div className="md:col-span-3">
              <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('emailAddress')}</label>
              <input className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all" type="email" defaultValue="alex@fittrack.pro"/>
            </div>
            <div className="md:col-span-2">
              <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('weight')}</label>
              <input className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all" type="number" defaultValue="82.5"/>
            </div>
            <div className="md:col-span-2">
              <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('height')}</label>
              <input className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all" type="number" defaultValue="180"/>
            </div>
            <div className="md:col-span-2">
              <label className="text-xs font-bold uppercase tracking-widest text-slate-500 block mb-2">{t('bodyFat')}</label>
              <input className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all" type="number" defaultValue="12.5"/>
            </div>
          </div>
          
          <div className="bg-white/5 rounded-2xl p-6 border border-border-dark flex flex-col md:flex-row justify-between items-center gap-6">
            <div className="flex items-center gap-4">
              <div className="size-12 rounded-full bg-primary/10 flex items-center justify-center text-primary">
                <span className="material-symbols-outlined">monitor_heart</span>
              </div>
              <div>
                <h4 className="text-xl font-bold text-white flex items-center gap-2">
                  {t('healthScore')}
                  <span className="material-symbols-outlined text-green-500 text-lg">verified</span>
                </h4>
                <p className="text-xs text-slate-500">BMI: 25.4 | Estimated 1RM Potential: 420kg Total</p>
              </div>
            </div>
            <button className="px-8 py-3 bg-primary text-white rounded-xl font-bold shadow-lg shadow-primary/20 hover:scale-105 active:scale-95 transition-all" type="button">{t('saveChanges')}</button>
          </div>
        </form>
      </div>
    </div>
  );
};
