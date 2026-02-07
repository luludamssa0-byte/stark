
import React, { useState } from 'react';
import { INITIAL_LOGS, PREINSTALLED_EXERCISES } from '../constants';
import { WorkoutLog } from '../types';
import { useLanguage } from '../LanguageContext';
import { useWorkouts } from '../WorkoutContext';

export const WorkoutLogs: React.FC = () => {
  const { t } = useLanguage();
  const { saveWorkout, setStartWorkoutOpen } = useWorkouts();
  const [logs] = useState<WorkoutLog[]>(INITIAL_LOGS);
  const [showExerciseModal, setShowExerciseModal] = useState(false);
  const [showWorkoutModal, setShowWorkoutModal] = useState(false);
  const [selectedExercises, setSelectedExercises] = useState<string[]>([]);
  const [workoutName, setWorkoutName] = useState('');
  const [restTime, setRestTime] = useState(60);

  const toggleExerciseSelection = (exercise: string) => {
    setSelectedExercises(prev => 
      prev.includes(exercise) 
        ? prev.filter(e => e !== exercise) 
        : [...prev, exercise]
    );
  };

  const handleSaveWorkout = () => {
    if (!workoutName.trim()) return;
    saveWorkout({
      name: workoutName,
      exercises: selectedExercises,
      restTime: restTime,
    });
    setWorkoutName('');
    setSelectedExercises([]);
    setRestTime(60);
    setShowWorkoutModal(false);
  };

  return (
    <div className="p-4 md:p-8 max-w-[1400px] mx-auto w-full space-y-8 animate-in slide-in-from-bottom duration-500">
      <header className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-6 mb-8">
        <h1 className="text-4xl md:text-5xl font-black tracking-tight text-white leading-none">
          {t('workoutLogs')}
        </h1>
        <div className="flex flex-wrap items-center gap-2">
          <button 
            onClick={() => setStartWorkoutOpen(true)} 
            className="flex items-center justify-center gap-1.5 px-4 h-9 rounded-lg bg-surface-dark border border-primary/20 text-primary text-xs font-black hover:bg-primary/10 transition-all"
          >
            <span className="material-symbols-outlined text-[18px]">history</span>
            <span>{t('myWorkouts')}</span>
          </button>
          <button 
            onClick={() => setShowExerciseModal(true)} 
            className="flex items-center justify-center gap-1.5 px-4 h-9 rounded-lg bg-surface-dark border border-border-dark text-white text-xs font-bold hover:bg-surface-dark/80 transition-all hover:border-primary/50"
          >
            <span className="material-symbols-outlined text-[18px]">add_circle</span>
            <span>{t('newExercise')}</span>
          </button>
          <button 
            onClick={() => setShowWorkoutModal(true)}
            className="flex items-center justify-center gap-1.5 px-5 h-9 rounded-lg bg-primary text-white text-xs font-black shadow-[0_0_15px_rgba(119,52,218,0.3)] hover:shadow-primary/50 transition-all active:scale-95"
          >
            <span className="material-symbols-outlined text-[18px]">add_box</span>
            <span>{t('createWorkout')}</span>
          </button>
        </div>
      </header>

      {/* Activity Log Table */}
      <div className="bg-surface-dark/40 border border-border-dark rounded-2xl overflow-hidden shadow-2xl">
        <div className="flex flex-wrap items-center justify-between p-6 border-b border-border-dark gap-4">
          <h3 className="text-lg font-bold flex items-center gap-2 text-white">
            <span className="material-symbols-outlined text-primary">format_list_bulleted</span>
            {t('activityLog')}
          </h3>
          <div className="relative w-full sm:w-64">
            <span className="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-[#a89fb7] text-[18px]">search</span>
            <input 
              className="bg-black border border-border-dark rounded-lg pl-9 pr-4 py-2 text-sm focus:ring-primary focus:border-primary w-full text-white placeholder-gray-500 shadow-inner" 
              placeholder={t('searchExercises')} 
              type="text"
            />
          </div>
        </div>
        <div className="overflow-x-auto custom-scrollbar">
          <table className="w-full text-left min-w-[700px]">
            <thead>
              <tr className="bg-white/5 border-b border-border-dark">
                {['DATA', 'EXERCÍCIO', 'PESO (KG)', 'REPETIÇÕES', 'VOLUME', 'SESSÃO DE TREINO'].map(h => (
                  <th key={h} className="px-6 py-4 text-[10px] font-black uppercase text-[#a89fb7] tracking-wider">
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-border-dark/50 text-[13px]">
              {logs.map((row) => (
                <tr key={row.id} className="hover:bg-white/5 transition-colors group">
                  <td className="px-6 py-4 text-[#a89fb7]">{row.date}</td>
                  <td className="px-6 py-4 font-bold text-white text-base">{row.exercise}</td>
                  <td className="px-6 py-4 font-bold text-white"><span className="font-mono">{row.weight}</span> <span className="text-[10px] text-slate-500 ml-1">kg</span></td>
                  <td className="px-6 py-4 font-bold text-white font-mono">{row.reps}</td>
                  <td className="px-6 py-4">
                    {row.tonnage > 0 ? 
                      <span className="bg-primary/20 text-primary border border-primary/30 px-3 py-1 rounded-md font-black text-xs">{row.tonnage}</span>
                      : <span className="text-slate-600">—</span>
                    }
                  </td>
                  <td className="px-6 py-4 text-[#a89fb7]">{row.workoutName}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Create Workout Modal */}
      {showWorkoutModal && (
        <div className="fixed inset-0 z-[60] flex items-center justify-center p-4">
          <div className="absolute inset-0 bg-black/80 backdrop-blur-md" onClick={() => setShowWorkoutModal(false)}></div>
          <div className="relative w-full max-w-xl bg-modal-bg border border-border-dark rounded-3xl overflow-hidden shadow-[0_0_100px_rgba(119,52,218,0.2)] animate-in zoom-in-95 duration-200">
            <header className="p-6 border-b border-border-dark flex items-center justify-between">
              <h2 className="text-xl font-black text-white flex items-center gap-2 italic uppercase">
                <span className="material-symbols-outlined text-primary">add_box</span>
                {t('createWorkout')}
              </h2>
              <button onClick={() => setShowWorkoutModal(false)} className="size-10 flex items-center justify-center rounded-full hover:bg-white/10 transition-colors">
                <span className="material-symbols-outlined">close</span>
              </button>
            </header>
            
            <div className="p-6 space-y-6">
              <div>
                <label className="text-[10px] font-black uppercase tracking-[0.2em] text-slate-500 block mb-3">{t('workoutNameLabel')}</label>
                <input 
                  type="text" 
                  value={workoutName}
                  onChange={(e) => setWorkoutName(e.target.value)}
                  className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all font-bold placeholder-slate-700" 
                  placeholder="e.g. Legs & Core Overload"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div className="col-span-2 sm:col-span-1">
                  <label className="text-[10px] font-black uppercase tracking-[0.2em] text-slate-500 block mb-3">{t('restTimeLabel')}</label>
                  <div className="relative">
                    <input 
                      type="number" 
                      value={restTime}
                      onChange={(e) => setRestTime(parseInt(e.target.value) || 0)}
                      className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white focus:ring-primary focus:border-primary outline-none transition-all font-mono" 
                    />
                    <span className="absolute right-4 top-1/2 -translate-y-1/2 text-slate-600 text-xs font-bold">SEC</span>
                  </div>
                </div>
              </div>

              <div>
                <label className="text-[10px] font-black uppercase tracking-[0.2em] text-slate-500 block mb-3">{t('selectExercisesLabel')}</label>
                <div className="bg-black/40 border border-border-dark rounded-2xl h-[200px] overflow-y-auto custom-scrollbar p-2 space-y-1">
                  {PREINSTALLED_EXERCISES.map((ex) => (
                    <button 
                      key={ex}
                      type="button"
                      onClick={() => toggleExerciseSelection(ex)}
                      className={`w-full flex items-center justify-between p-3 rounded-xl transition-all ${
                        selectedExercises.includes(ex) 
                          ? 'bg-primary/20 text-white border border-primary/30 ring-1 ring-primary/20' 
                          : 'text-slate-400 hover:bg-white/5 border border-transparent'
                      }`}
                    >
                      <span className="text-sm font-bold">{ex}</span>
                      <span className="material-symbols-outlined text-sm">
                        {selectedExercises.includes(ex) ? 'check_circle' : 'add'}
                      </span>
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <footer className="p-6 border-t border-border-dark flex gap-3">
              <button 
                type="button"
                onClick={() => setShowWorkoutModal(false)}
                className="flex-1 py-3.5 rounded-xl border border-border-dark text-slate-400 font-bold hover:bg-white/5 hover:text-white transition-all"
              >
                {t('cancel')}
              </button>
              <button 
                type="button"
                onClick={handleSaveWorkout}
                className="flex-[2] py-3.5 bg-primary rounded-xl text-white font-black uppercase tracking-widest shadow-lg shadow-primary/20 hover:shadow-primary/40 active:scale-[0.98] transition-all disabled:opacity-50 disabled:cursor-not-allowed"
                disabled={!workoutName.trim() || selectedExercises.length === 0}
              >
                {t('saveWorkout')}
              </button>
            </footer>
          </div>
        </div>
      )}

      {/* Placeholder for New Exercise Modal */}
      {showExerciseModal && (
        <div className="fixed inset-0 z-[60] flex items-center justify-center p-4">
          <div className="absolute inset-0 bg-black/80 backdrop-blur-md" onClick={() => setShowExerciseModal(false)}></div>
          <div className="relative w-full max-w-md bg-modal-bg border border-border-dark rounded-3xl p-8 shadow-2xl animate-in zoom-in-95">
             <h2 className="text-2xl font-black text-white mb-6 uppercase italic tracking-tighter">{t('newExercise')}</h2>
             <div className="space-y-4">
                <input className="w-full bg-black border border-border-dark rounded-xl px-4 py-3 text-white outline-none" placeholder="Exercise name..." />
                <button onClick={() => setShowExerciseModal(false)} className="w-full py-4 bg-primary text-white rounded-xl font-bold uppercase tracking-widest">{t('saveChanges')}</button>
             </div>
          </div>
        </div>
      )}
    </div>
  );
};
