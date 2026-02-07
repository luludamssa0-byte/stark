
import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { 
  OffensiveStreak, 
  getStreak, 
  processOffensiveStreak, 
  checkStreakDecay, 
  ValidActionType,
  getStreakTier,
  StreakTier
} from './services/streakService.ts';

interface StreakContextType {
  streak: OffensiveStreak;
  tier: StreakTier;
  logStreakAction: (action: ValidActionType) => void;
}

const StreakContext = createContext<StreakContextType | undefined>(undefined);

export const StreakProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [streak, setStreak] = useState<OffensiveStreak>(getStreak("current-user"));

  useEffect(() => {
    // Initial decay check on mount
    const updated = checkStreakDecay("current-user");
    setStreak(updated);

    // Set up a periodic check for decay (every hour)
    const interval = setInterval(() => {
      setStreak(checkStreakDecay("current-user"));
    }, 1000 * 60 * 60);

    return () => clearInterval(interval);
  }, []);

  const logStreakAction = (action: ValidActionType) => {
    const updated = processOffensiveStreak("current-user", action);
    setStreak(updated);
  };

  const tier = getStreakTier(streak.currentStreak);

  return (
    <StreakContext.Provider value={{ streak, tier, logStreakAction }}>
      {children}
    </StreakContext.Provider>
  );
};

export const useStreak = () => {
  const context = useContext(StreakContext);
  if (!context) throw new Error('useStreak must be used within a StreakProvider');
  return context;
};
