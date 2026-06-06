
import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useLanguage } from '../LanguageContext.tsx';
import { useWorkouts } from '../WorkoutContext.tsx';

const SidebarLink: React.FC<{ to: string; icon: string; label: string; onClick?: () => void }> = ({ to, icon, label, onClick }) => {
  const location = useLocation();
  const isActive = location.pathname === to || (to !== '/' && location.pathname.startsWith(to));
  
  const activeClass = "bg-primary/10 text-primary font-bold ring-1 ring-primary/20";
  const inactiveClass = "text-slate-400 hover:bg-white/5 hover:text-white transition-all duration-300";
  
  return (
    <Link 
      to={to} 
      onClick={onClick}
      className={`flex items-center gap-3 px-5 py-3.5 rounded-2xl transition-all ${isActive ? activeClass : inactiveClass}`}
    >
      <span className="material-symbols-outlined text-[22px]">{icon}</span>
      <span className="text-[13px] font-bold tracking-tight">{label}</span>
    </Link>
  );
};

interface SidebarProps {
  isOpen: boolean;
  onClose: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ isOpen, onClose }) => {
  const { t } = useLanguage();
  const { setStartWorkoutOpen } = useWorkouts();
  
  return (
    <aside className={`
      fixed md:sticky top-0 left-0 h-screen bg-background-dark border-r border-border-dark flex flex-col shrink-0 z-50
      transition-transform duration-300 ease-in-out w-[280px]
      ${isOpen ? 'translate-x-0' : '-translate-x-full md:translate-x-0'}
    `}>
      <div className="p-8 flex flex-col h-full">
        {/* Brand Section */}
        <div className="flex items-center justify-between mb-12">
          <div className="flex items-center gap-3.5">
            <div className="size-11 bg-gradient-to-br from-primary to-[#9333ea] rounded-2xl flex items-center justify-center shadow-[0_0_25px_rgba(119,52,218,0.4)] transition-transform hover:scale-105 active:scale-95 cursor-pointer">
              <span className="material-symbols-outlined text-white text-2xl font-black">bolt</span>
            </div>
            <div>
              <h1 className="text-white text-xl font-black tracking-tight leading-none">Pro Tracker</h1>
              <p className="text-primary text-[10px] uppercase tracking-[0.2em] font-black mt-1 opacity-80">Elite Member</p>
            </div>
          </div>
          
          <button 
            onClick={onClose}
            className="p-2 text-slate-500 hover:text-white hover:bg-white/5 rounded-xl transition-all md:hidden"
            aria-label="Close sidebar"
          >
            <span className="material-symbols-outlined text-[20px]">side_navigation</span>
          </button>
        </div>

        {/* Navigation Links */}
        <nav className="flex flex-col gap-2.5 flex-1 overflow-y-auto custom-scrollbar pr-1">
          <SidebarLink to="/" icon="grid_view" label={t('dashboard')} onClick={onClose} />
          <SidebarLink to="/jarvis" icon="smart_toy" label="Jarvis" onClick={onClose} />
          <SidebarLink to="/diet" icon="restaurant" label={t('diet')} onClick={onClose} />
          <SidebarLink to="/logs" icon="fitness_center" label={t('workoutLogs')} onClick={onClose} />
          <SidebarLink to="/analytics-adv" icon="monitoring" label={t('advAnalytics')} onClick={onClose} />
          <SidebarLink to="/calendar" icon="calendar_month" label={t('calendar')} onClick={onClose} />
          <SidebarLink to="/community" icon="group" label={t('community')} onClick={onClose} />
        </nav>

        {/* Bottom Actions */}
        <div className="mt-auto pt-8 space-y-6">
          <SidebarLink to="/settings" icon="settings" label={t('settings')} onClick={onClose} />
          
          <button 
            onClick={() => {
              setStartWorkoutOpen(true);
              onClose();
            }}
            className="w-full py-4 bg-primary text-white rounded-2xl font-black text-sm uppercase tracking-widest shadow-[0_10px_30px_rgba(119,52,218,0.3)] hover:shadow-primary/50 hover:scale-[1.02] active:scale-95 transition-all flex items-center justify-center gap-3"
          >
            Start Workout
          </button>
        </div>
      </div>
    </aside>
  );
};
