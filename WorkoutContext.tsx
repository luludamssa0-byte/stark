
import React, { createContext, useContext, useState, ReactNode } from 'react';
import { WorkoutTemplate } from './types.ts';

interface WorkoutContextType {
  savedWorkouts: WorkoutTemplate[];
  saveWorkout: (workout: Omit<WorkoutTemplate, 'id' | 'createdAt'>) => void;
  isStartWorkoutOpen: boolean;
  setStartWorkoutOpen: (isOpen: boolean) => void;
}

const WorkoutContext = createContext<WorkoutContextType | undefined>(undefined);

export const WorkoutProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [savedWorkouts, setSavedWorkouts] = useState<WorkoutTemplate[]>([
    {
      id: '1',
      name: 'Leg Day A (Heavy)',
      exercises: ['Barbell Squat', 'Leg Press'],
      restTime: 120,
      createdAt: new Date().toISOString()
    },
    {
      id: '2',
      name: 'Push Day B (Hypertrophy)',
      exercises: ['Barbell Bench Press', 'Overhead Press'],
      restTime: 90,
      createdAt: new Date().toISOString()
    }
  ]);
  const [isStartWorkoutOpen, setStartWorkoutOpen] = useState(false);

  const saveWorkout = (workout: Omit<WorkoutTemplate, 'id' | 'createdAt'>) => {
    const newWorkout: WorkoutTemplate = {
      ...workout,
      id: Math.random().toString(36).substr(2, 9),
      createdAt: new Date().toISOString(),
    };
    setSavedWorkouts(prev => [newWorkout, ...prev]);
  };

  return (
    <WorkoutContext.Provider value={{ savedWorkouts, saveWorkout, isStartWorkoutOpen, setStartWorkoutOpen }}>
      {children}
    </WorkoutContext.Provider>
  );
};

export const useWorkouts = () => {
  const context = useContext(WorkoutContext);
  if (!context) throw new Error('useWorkouts must be used within a WorkoutProvider');
  return context;
};
