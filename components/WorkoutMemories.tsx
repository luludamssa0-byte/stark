
import React from 'react';
import { useWorkouts } from '../WorkoutContext.tsx';
import { useLanguage } from '../LanguageContext.tsx';

interface WorkoutMemoriesProps {
  onClose: () => void;
}

export const WorkoutMemories: React.FC<WorkoutMemoriesProps> = ({ onClose }) => {
  const { savedWorkouts } = useWorkouts();
  const { t } = useLanguage();

  return (
    <div className="fixed inset-0 z-[100] flex flex-col animate-in fade-in duration-300">
      <div className="absolute inset-0 bg-background-dark/95 backdrop-blur-xl" onClick={onClose} />
      
      <div className="relative flex-1 flex flex-col max-w-5xl mx-auto w-full p-6 md:p-12 overflow-y-auto custom-scrollbar">
        <header className="flex justify-between items-center mb-12">
          <div className="space-y-1">
            <h2 className="text-3xl md:text-5xl font-black text-white italic tracking-tight leading-none uppercase">
              {t('workoutMemoriesTitle')}
            </h2>
            <p className="text-slate-500 font-bold">{t('startWorkoutPrompt')}</p>
          </div>
          <button 
            onClick={onClose}
            className="size-12 rounded-full bg-white/5 flex items-center justify-center hover:bg-primary transition-all group"
          >
            <span className="material-symbols-outlined text-white group-hover:scale-110">close</span>
          </button>
        </header>

        {savedWorkouts.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {savedWorkouts.map((workout) => (
              <div 
                key={workout.id} 
                className="bg-surface-dark border border-border-dark p-6 rounded-3xl flex flex-col gap-6 hover:border-primary/50 transition-all group shadow-2xl relative overflow-hidden"
              >
                <div className="absolute -top-4 -right-4 opacity-5 group-hover:opacity-10 transition-opacity">
                  <span className="material-symbols-outlined text-7xl font-black">history</span>
                </div>

                <div className="space-y-1 relative">
                  <h3 className="text-xl font-bold text-white group-hover:text-primary transition-colors">{workout.name}</h3>
                  <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest">
                    {workout.exercises.length} Exercises • {workout.restTime}s Rest
                  </p>
                </div>

                <div className="flex flex-wrap gap-2">
                  {workout.exercises.map((ex, idx) => (
                    <span key={idx} className="px-2 py-1 bg-white/5 rounded-lg border border-white/5 text-[10px] text-slate-400 font-bold uppercase truncate max-w-full">
                      {ex}
                    </span>
                  ))}
                </div>

                <button className="mt-auto w-full py-3.5 bg-primary/10 border border-primary/20 text-primary rounded-2xl font-black text-xs uppercase tracking-widest hover:bg-primary hover:text-white transition-all active:scale-95 shadow-lg shadow-primary/5">
                  {t('beginSession')}
                </button>
              </div>
            ))}
          </div>
        ) : (
          <div className="flex-1 flex flex-col items-center justify-center text-center space-y-6 opacity-60">
            <div className="size-24 rounded-full bg-white/5 flex items-center justify-center">
              <span className="material-symbols-outlined text-5xl text-slate-700">fitness_center</span>
            </div>
            <div>
              <p className="text-xl font-bold text-white">{t('noWorkoutsSaved')}</p>
              <p className="text-sm text-slate-500 mt-2">Go to the Treinos page and create a new workout to see it here.</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
