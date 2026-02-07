
export enum ValidActionType {
  FOOD_SCAN = "FOOD_SCAN",
  MANUAL_CORRECTION = "MANUAL_CORRECTION",
  MEAL_CONFIRMATION = "MEAL_CONFIRMATION",
  DAILY_LOG_COMPLETE = "DAILY_LOG_COMPLETE"
}

export interface OffensiveStreak {
  userId: string;
  currentStreak: number;
  longestStreak: number;
  lastValidAction: number;
  streakStatus: "ACTIVE" | "BROKEN";
}

export type StreakTier = "BEGINNER" | "COMMITTED" | "ADVANCED" | "ELITE" | "LEGENDARY";

const STORAGE_KEY = "stark_internal_streak";

const INITIAL_STREAK: OffensiveStreak = {
  userId: "current-user",
  currentStreak: 0,
  longestStreak: 0,
  lastValidAction: 0,
  streakStatus: "BROKEN"
};

/**
 * Validates if an action should contribute to the streak.
 * Only high-value nutritional or workout actions count.
 */
export function isValidStreakAction(action: string): boolean {
  return Object.values(ValidActionType).includes(action as ValidActionType);
}

/**
 * Internal logic to calculate the streak tier based on count.
 */
export function getStreakTier(streak: number): StreakTier {
  if (streak >= 60) return "LEGENDARY";
  if (streak >= 30) return "ELITE";
  if (streak >= 14) return "ADVANCED";
  if (streak >= 7) return "COMMITTED";
  return "BEGINNER";
}

/**
 * Core engine to process user actions and update streak state.
 * Uses a 24-hour rolling window as specified.
 */
export function processOffensiveStreak(userId: string, action: ValidActionType): OffensiveStreak {
  const streak = getStreak(userId);
  const now = Date.now();

  // Handle first action ever
  if (streak.lastValidAction === 0) {
    streak.currentStreak = 1;
    streak.streakStatus = "ACTIVE";
    streak.lastValidAction = now;
    streak.longestStreak = 1;
    saveStreak(streak);
    return streak;
  }

  const hoursSinceLast = (now - streak.lastValidAction) / (1000 * 60 * 60);

  // rolling window: 24 hours
  if (hoursSinceLast <= 24) {
    // Increment streak if action is within the window
    // Note: To avoid hyper-inflation from rapid actions, 
    // real implementations often check if it's a new day, 
    // but we follow the requested pseudo-code logic here.
    streak.currentStreak += 1;
    streak.streakStatus = "ACTIVE";
  } else {
    // Reset if window was missed
    streak.currentStreak = 1;
    streak.streakStatus = "BROKEN";
  }

  streak.lastValidAction = now;
  streak.longestStreak = Math.max(streak.longestStreak, streak.currentStreak);

  saveStreak(streak);
  return streak;
}

/**
 * Checks if the streak should be marked as broken due to inactivity.
 */
export function checkStreakDecay(userId: string): OffensiveStreak {
  const streak = getStreak(userId);
  if (streak.lastValidAction === 0) return streak;

  const hoursIdle = (Date.now() - streak.lastValidAction) / (1000 * 60 * 60);

  if (hoursIdle > 24) {
    streak.streakStatus = "BROKEN";
    saveStreak(streak);
  }
  return streak;
}

// Persistence Helpers
export function getStreak(userId: string): OffensiveStreak {
  const data = localStorage.getItem(`${STORAGE_KEY}_${userId}`);
  return data ? JSON.parse(data) : { ...INITIAL_STREAK, userId };
}

function saveStreak(streak: OffensiveStreak): void {
  localStorage.setItem(`${STORAGE_KEY}_${streak.userId}`, JSON.stringify(streak));
}
