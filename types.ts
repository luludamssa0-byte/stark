
export interface WorkoutLog {
  id: string;
  date: string;
  exercise: string;
  weight: number;
  reps: number;
  tonnage: number;
  workoutName: string;
}

export interface UserProfile {
  name: string;
  email: string;
  weight: number;
  height: number;
  bodyFat: number;
}

export interface WorkoutTemplate {
  id: string;
  name: string;
  exercises: string[];
  restTime: number;
  createdAt: string;
}
