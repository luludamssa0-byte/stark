
import { WorkoutLog } from './types';

export const INITIAL_LOGS: WorkoutLog[] = [
  { id: '1', date: 'Oct 24', exercise: 'Barbell Squat', weight: 225, reps: 5, tonnage: 1125, workoutName: 'Leg Day A' },
  { id: '2', date: 'Oct 24', exercise: 'Bench Press', weight: 185, reps: 8, tonnage: 1480, workoutName: 'Push Day B' },
  { id: '3', date: 'Oct 23', exercise: 'Deadlift', weight: 315, reps: 3, tonnage: 945, workoutName: 'Pull Day A' },
  { id: '4', date: 'Oct 23', exercise: 'Pull Ups', weight: 0, reps: 12, tonnage: 0, workoutName: 'Pull Day A' },
];

export const PREINSTALLED_EXERCISES = [
  "Barbell Bench Press", "Barbell Squat", "Deadlift", "Overhead Press", 
  "Barbell Row", "Pull Ups", "Dumbbell Lateral Raise", "Leg Press"
];
