
import React, { createContext, useContext, useState, ReactNode } from 'react';

type Language = 'en' | 'pt';

interface Translations {
  [key: string]: {
    en: string;
    pt: string;
  };
}

export const translations: Translations = {
  dashboard: { en: 'Dashboard', pt: 'Painel' },
  workoutLogs: { en: 'Workouts', pt: 'Treinos' },
  advAnalytics: { en: 'Analytics', pt: 'Análise' },
  settings: { en: 'Settings', pt: 'Configurações' },
  calendar: { en: 'Plan', pt: 'Plano' },
  community: { en: 'Community', pt: 'Comunidade' },
  diet: { en: 'Diet', pt: 'Dieta' },
  dietScan: { en: 'AI Diet Scan', pt: 'Scanner de Dieta IA' },
  dietDesc: { en: 'Analyze food images or labels for instant nutrition data.', pt: 'Analise fotos de pratos ou rótulos para dados nutricionais instantâneos.' },
  captureFood: { en: 'Capture Food', pt: 'Capturar Alimento' },
  analyzingFood: { en: 'AI is analyzing your meal...', pt: 'IA está analisando sua refeição...' },
  nutritionalReport: { en: 'Nutritional Report', pt: 'Relatório Nutricional' },
  calories: { en: 'Calories', pt: 'Calorias' },
  proteins: { en: 'Proteins', pt: 'Proteínas' },
  carbs: { en: 'Carbohydrates', pt: 'Carboidratos' },
  fats: { en: 'Fats', pt: 'Gorduras' },
  fibers: { en: 'Fibers', pt: 'Fibras' },
  sodium: { en: 'Sodium', pt: 'Sódio' },
  sugars: { en: 'Sugars', pt: 'Açúcares' },
  addedSugars: { en: 'Added Sugars', pt: 'Açúcares Adicionados' },
  potassium: { en: 'Potassium', pt: 'Potássio' },
  magnesium: { en: 'Magnesium', pt: 'Magnésio' },
  vitamins: { en: 'Vitamins & Minerals', pt: 'Vitaminas e Minerais' },
  commandCenter: { en: 'Command Center', pt: 'Centro de Comando' },
  searchPlaceholder: { en: 'Global search...', pt: 'Busca global...' },
  dailyVolume: { en: 'Daily Volume Trend', pt: 'Tendência de Volume Diário' },
  volumeDesc: { en: 'Total kg moved per session across your current cycle.', pt: 'Total de kg movidos por sessão no seu ciclo atual.' },
  aiInsightHeader: { en: 'AI Coach Insight', pt: 'Insight do Treinador IA' },
  quickLog: { en: 'Quick Log', pt: 'Registro Rápido' },
  exercise: { en: 'Exercise', pt: 'Exercício' },
  weight: { en: 'Weight (kg)', pt: 'Peso (kg)' },
  reps: { en: 'Reps', pt: 'Repetições' },
  recordSet: { en: 'Record Set', pt: 'Registrar Série' },
  recentActivity: { en: 'Recent Activity', pt: 'Atividade Recente' },
  viewHistory: { en: 'View Full History', pt: 'Ver Histórico Completo' },
  workoutSession: { en: 'Workout Session', pt: 'Sessão de Treino' },
  volume: { en: 'Volume', pt: 'Volume' },
  date: { en: 'Date', pt: 'Data' },
  newExercise: { en: 'New Exercise', pt: 'Novo Exercício' },
  createWorkout: { en: 'Create Workout', pt: 'Criar Treino' },
  myWorkouts: { en: 'Workouts', pt: 'Treinos' },
  weeklyTonnage: { en: 'Weekly Tonnage', pt: 'Tonelagem Semanal' },
  setsLogged: { en: 'Sets Logged', pt: 'Séries Registradas' },
  prsHit: { en: 'PRs Hit', pt: 'Recordes Batidos' },
  activityLog: { en: 'Recent Activity Log', pt: 'Log de Atividade Recente' },
  searchExercises: { en: 'Search exercises...', pt: 'Buscar exercícios...' },
  language: { en: 'Language', pt: 'Idioma' },
  languageDesc: { en: 'Select your preferred interface language', pt: 'Selecione seu idioma de interface preferido' },
  permissions: { en: 'Permissions', pt: 'Permissões' },
  permissionsDesc: { en: 'Manage access to your device hardware for AI features.', pt: 'Gerencie o acesso ao hardware do seu dispositivo para recursos de IA.' },
  camera: { en: 'Camera', pt: 'Câmera' },
  microphone: { en: 'Microphone', pt: 'Microfone' },
  cameraAccessDesc: { en: 'Required for Diet Scan and image analysis.', pt: 'Necessário para Scanner de Dieta e análise de imagens.' },
  micAccessDesc: { en: 'Required for Voice Coaching and voice logs.', pt: 'Necessário para Treinador de Voz e logs por voz.' },
  profileInfo: { en: 'Profile Information', pt: 'Informações do Perfil' },
  profileDesc: { en: 'Update your personal details and physical metrics for precision tracking.', pt: 'Atualize seus detalhes pessoais e métricas físicas para um rastreamento preciso.' },
  displayName: { en: 'Display Name', pt: 'Nome de Exibição' },
  emailAddress: { en: 'Email Address', pt: 'Endereço de E-mail' },
  height: { en: 'Height (cm)', pt: 'Altura (cm)' },
  bodyFat: { en: 'Body Fat (%)', pt: 'Gordura Corporal (%)' },
  saveChanges: { en: 'Save Changes', pt: 'Salvar Alterações' },
  healthScore: { en: 'Health Score: Strong', pt: 'Pontuação de Saúde: Forte' },
  coachingAnalyzing: { en: 'Analyzing your microcycle...', pt: 'Analisando seu microciclo...' },
  
  // Advanced Analytics
  advAnalyticsTitle: { en: 'Advanced Analytics', pt: 'Análise Avançada' },
  microcyclePerf: { en: 'Monitoring microcycle 14-day performance', pt: 'Monitorando o desempenho do microciclo de 14 dias' },
  export: { en: 'Export', pt: 'Exportar' },
  activeMicrocycle: { en: 'Active Microcycle', pt: 'Microciclo Ativo' },
  completed: { en: 'Completed', pt: 'Concluído' },
  remaining: { en: 'Remaining', pt: 'Restante' },
  viewBreakdown: { en: 'View Breakdown', pt: 'Ver Detalhamento' },
  avgIntensity: { en: 'Avg Intensity', pt: 'Intensidade Média' },
  currentRank: { en: 'Current Rank', pt: 'Ranking Atual' },
  volumeTrendDesc: { en: 'Workout intensity over last 14 days', pt: 'Intensidade do treino nos últimos 14 dias' },
  average: { en: 'Average', pt: 'Média' },
  vsAvg: { en: 'vs avg', pt: 'vs média' },
  volumeMuscleGroup: { en: 'Volume by Muscle Group', pt: 'Volume por Grupo Muscular' },
  sectionConstruction: { en: 'Section under construction', pt: 'Seção em construção' },
  microcycleHistory: { en: 'Microcycle History', pt: 'Histórico de Microciclos' },
  previousDataLoading: { en: 'Previous phases data loading...', pt: 'Dados das fases anteriores carregando...' },
  noMicrocyclesFound: { en: 'No microcycles found', pt: 'Nenhum microciclo encontrado' },
  insufficientVolume: { en: 'You do not have enough volume data', pt: 'Você não possui volume suficiente' },
  chest: { en: 'Chest', pt: 'Peito' },
  back: { en: 'Back', pt: 'Costas' },
  legs: { en: 'Legs', pt: 'Pernas' },
  shoulders: { en: 'Shoulders', pt: 'Ombros' },
  arms: { en: 'Arms', pt: 'Braços' },

  // Workout Creation Modal
  workoutNameLabel: { en: 'Workout Name', pt: 'Nome do Treino' },
  selectExercisesLabel: { en: 'Select Exercises', pt: 'Selecionar Exercícios' },
  restTimeLabel: { en: 'Rest Time (seconds)', pt: 'Tempo de Descanso (segundos)' },
  saveWorkout: { en: 'Save Workout', pt: 'Salvar Treino' },
  cancel: { en: 'Cancel', pt: 'Cancelar' },

  // Workout Memories
  workoutMemoriesTitle: { en: 'Workout Memories', pt: 'Treinos Salvos' },
  startWorkoutPrompt: { en: 'Choose a workout to start your session.', pt: 'Escolha um treino para começar sua sessão.' },
  beginSession: { en: 'Begin Session', pt: 'Iniciar Sessão' },
  noWorkoutsSaved: { en: 'No workout templates found.', pt: 'Nenhum modelo de treino encontrado.' },

  // Diet Dashboard (Cal AI inspired)
  caloriesEaten: { en: 'calories eaten', pt: 'calorias ingeridas' },
  recentlyUploaded: { en: 'Recently uploaded', pt: 'Enviados recentemente' },
  proteinEaten: { en: 'Protein eaten', pt: 'Proteína ingerida' },
  carbsEaten: { en: 'Carbs eaten', pt: 'Carb. ingeridos' },
  fatEaten: { en: 'Fat eaten', pt: 'Gordura ingerida' },
  saveLog: { en: 'Save Log', pt: 'Salvar Log' },
  uncertainty: { en: 'Estimation Uncertainty', pt: 'Incerteza da Estimativa' },
  lowConfidenceAlert: { en: 'Confidence score is low. Do you want to manually correct this item?', pt: 'Nível de confiança baixo. Deseja corrigir este item manualmente?' },
  methodologyTitle: { en: 'How we calculate this', pt: 'Como calculamos isso' },
  methodologyDesc: { en: 'Calculations based on computer vision, 3D volume reconstruction (MiDaS/Depth Anything), and scientific food density tables (USDA/TBCA). Approximate values (±12%).', pt: 'Cálculos baseados em visão computacional, reconstrução de volume 3D (MiDaS/Depth Anything) e tabelas científicas de densidade (USDA/TBCA). Valores aproximados (±12%).' },
  confidenceLevel: { en: 'Confidence Level', pt: 'Nível de Confiança' },
  delete: { en: 'Delete', pt: 'Excluir' },
  confirmDelete: { en: 'Are you sure you want to delete this meal?', pt: 'Tem certeza que deseja excluir esta refeição?' },
  
  // Essential Micronutrients Layer
  essentialMicros: { en: 'Essential Micronutrients', pt: 'Micronutrientes Essenciais' },
  nutritionalQuality: { en: 'Nutritional Quality', pt: 'Qualidade Nutricional' },
  fiberSugarRatio: { en: 'Fiber/Sugar Ratio', pt: 'Razão Fibra/Açúcar' },
  sodiumPotassiumRatio: { en: 'Sodium/Potassium Ratio', pt: 'Razão Sódio/Potássio' },
  balanced: { en: 'Balanced', pt: 'Equilibrado' },
  unbalanced: { en: 'Unbalanced', pt: 'Desequilibrado' },
  microBalance: { en: 'Micro Balance', pt: 'Balanço de Micros' },
};

interface LanguageContextType {
  language: Language;
  setLanguage: (lang: Language) => void;
  t: (key: string) => string;
}

const LanguageContext = createContext<LanguageContextType | undefined>(undefined);

export const LanguageProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [language, setLanguage] = useState<Language>('pt');

  const t = (key: string) => {
    return translations[key]?.[language] || key;
  };

  return (
    <LanguageContext.Provider value={{ language, setLanguage, t }}>
      {children}
    </LanguageContext.Provider>
  );
};

export const useLanguage = () => {
  const context = useContext(LanguageContext);
  if (!context) throw new Error('useLanguage must be used within a LanguageProvider');
  return context;
};
