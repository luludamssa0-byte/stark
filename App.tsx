
import React, { useState } from 'react';
import { HashRouter as Router, Routes, Route } from 'react-router-dom';
import { Sidebar } from './components/Sidebar.tsx';
import { Dashboard } from './components/Dashboard.tsx';
import { WorkoutLogs } from './components/WorkoutLogs.tsx';
import { Settings } from './components/Settings.tsx';
import { AdvancedAnalytics } from './components/AdvancedAnalytics.tsx';
import { DietScan } from './components/DietScan.tsx';
import { Jarvis } from './components/Jarvis.tsx';
import { LanguageProvider, useLanguage } from './LanguageContext.tsx';
import { PermissionsProvider } from './PermissionsContext.tsx';
import { WorkoutProvider, useWorkouts } from './WorkoutContext.tsx';
import { StreakProvider } from './StreakContext.tsx';
import { WorkoutMemories } from './components/WorkoutMemories.tsx';

const Header: React.FC<{ onMenuClick: () => void }> = ({ onMenuClick }) => {
  const { t } = useLanguage();
  return (
    <header className="flex items-center justify-between px-4 md:px-8 py-4 border-b border-border-dark sticky top-0 bg-background-dark/80 backdrop-blur-md z-30">
      <div className="flex items-center gap-4">
        <button 
          onClick={onMenuClick}
          className="p-2 -ml-2 hover:bg-white/5 rounded-lg md:hidden text-slate-400 hover:text-white transition-colors"
        >
          <span className="material-symbols-outlined">menu</span>
        </button>
        <h2 className="text-lg md:text-xl font-bold tracking-tight text-white truncate">{t('commandCenter')}</h2>
      </div>
      <div className="flex items-center gap-3 md:gap-6">
        <div className="relative hidden lg:block">
          <span className="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-slate-500">search</span>
          <input 
            className="pl-10 pr-4 py-2 bg-white/5 border border-border-dark rounded-lg focus:ring-2 focus:ring-primary w-64 text-sm transition-all outline-none text-white" 
            placeholder={t('searchPlaceholder')} 
            type="text"
          />
        </div>
        <button className="p-2 hover:text-primary transition-colors relative">
          <span className="material-symbols-outlined text-xl md:text-2xl">notifications</span>
          <span className="absolute top-1 right-1 size-2 bg-primary rounded-full"></span>
        </button>
      </div>
    </header>
  );
};

const AppContent: React.FC = () => {
  const [isSidebarOpen, setSidebarOpen] = useState(false);
  const { isStartWorkoutOpen, setStartWorkoutOpen } = useWorkouts();

  return (
    <div className="flex min-h-screen bg-background-dark text-slate-100 font-manrope overflow-hidden text-sm md:text-base">
      {isSidebarOpen && (
        <div 
          className="fixed inset-0 bg-black/60 backdrop-blur-sm z-40 md:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}
      
      <Sidebar isOpen={isSidebarOpen} onClose={() => setSidebarOpen(false)} />
      
      <div className="flex-1 flex flex-col h-screen overflow-y-auto custom-scrollbar relative">
        <Header onMenuClick={() => setSidebarOpen(true)} />
        <main className="flex-1 pb-10">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/jarvis" element={<Jarvis />} />
            <Route path="/diet" element={<DietScan />} />
            <Route path="/logs" element={<WorkoutLogs />} />
            <Route path="/analytics-adv" element={<AdvancedAnalytics />} />
            <Route path="/settings" element={<Settings />} />
            <Route path="/calendar" element={<Dashboard />} /> 
            <Route path="/community" element={<Dashboard />} />
          </Routes>
        </main>
      </div>

      {isStartWorkoutOpen && <WorkoutMemories onClose={() => setStartWorkoutOpen(false)} />}
    </div>
  );
};

const App: React.FC = () => {
  return (
    <LanguageProvider>
      <PermissionsProvider>
        <WorkoutProvider>
          <StreakProvider>
            <Router>
              <AppContent />
            </Router>
          </StreakProvider>
        </WorkoutProvider>
      </PermissionsProvider>
    </LanguageProvider>
  );
};

export default App;
