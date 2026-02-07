
import React, { useState, useRef, useEffect } from 'react';
import { useLanguage } from '../LanguageContext.tsx';
import { usePermissions } from '../PermissionsContext.tsx';
import { useStreak } from '../StreakContext.tsx';
import { analyzeFoodImage, FoodAnalysis, ScanMode } from '../services/geminiService.ts';
import { ValidActionType } from '../services/streakService.ts';

interface LoggedMeal extends FoodAnalysis {
  id: string;
  timestamp: string;
  imageUrl?: string;
}

const MacroRing = ({ progress, color, label, current, goal, size = 'small', unit = 'G', icon = 'opacity' }: { progress: number, color: string, label: string, current: number, goal: number, size?: 'small' | 'large', unit?: string, icon?: string }) => {
  const radius = size === 'large' ? 80 : 35;
  const stroke = size === 'large' ? 12 : 6;
  const normalizedRadius = radius - stroke * 2;
  const circumference = normalizedRadius * 2 * Math.PI;
  const strokeDashoffset = circumference - (Math.min(1, progress / 100) * circumference);

  return (
    <div className={`flex flex-col items-center ${size === 'large' ? 'gap-2' : 'gap-1'}`}>
      <div className="relative flex items-center justify-center">
        <svg height={radius * 2} width={radius * 2} className="transform -rotate-90">
          <circle
            stroke="rgba(255,255,255,0.05)"
            fill="transparent"
            strokeWidth={stroke}
            r={normalizedRadius}
            cx={radius}
            cy={radius}
          />
          <circle
            stroke={color}
            fill="transparent"
            strokeWidth={stroke}
            strokeDasharray={circumference + ' ' + circumference}
            style={{ strokeDashoffset }}
            strokeLinecap="round"
            r={normalizedRadius}
            cx={radius}
            cy={radius}
            className="transition-all duration-1000 ease-out"
          />
        </svg>
        <div className="absolute flex flex-col items-center text-center">
          <span className="material-symbols-outlined text-white text-lg font-light opacity-80">
            {icon}
          </span>
        </div>
      </div>
      <div className="text-center mt-2">
        <p className="text-[11px] font-black text-white leading-none tracking-tight">{current}/{goal}{unit}</p>
        <p className="text-[9px] font-bold text-slate-500 uppercase tracking-widest mt-0.5">{label}</p>
      </div>
    </div>
  );
};

export const DietScan: React.FC = () => {
  const { t, language } = useLanguage();
  const { logStreakAction } = useStreak();
  
  const [view, setView] = useState<'dashboard' | 'camera' | 'result'>('dashboard');
  const [isMicrosExpanded, setIsMicrosExpanded] = useState(false);
  const [stream, setStream] = useState<MediaStream | null>(null);
  const [photo, setPhoto] = useState<string | null>(null);
  const [analyzing, setAnalyzing] = useState(false);
  const [result, setResult] = useState<FoodAnalysis | null>(null);
  const [cameraFacing, setCameraFacing] = useState<'user' | 'environment'>('environment');
  const [isHistoricalView, setIsHistoricalView] = useState(false);
  const [showFallback, setShowFallback] = useState(false);
  
  const [scanMode, setScanMode] = useState<ScanMode>(ScanMode.PHOTO_ONLY);
  const [userInputText, setUserInputText] = useState("");

  const [recentMeals, setRecentMeals] = useState<LoggedMeal[]>([
    {
      id: '1',
      food_name: 'Grilled Salmon',
      calories: 550,
      proteins: 35,
      carbs: 45,
      fats: 25,
      fibers: 5,
      sodium: 300,
      sugars: 2,
      sugars_added_g: 0,
      potassium_mg: 600,
      magnesium_mg: 50,
      vitamins_minerals: 'Vitamin D, B12',
      preparation_style: 'Grilled',
      portion_estimate: '200g',
      timestamp: '12:30pm',
      imageUrl: 'https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=200&h=200&fit=crop',
      source: ScanMode.TEXT_IMAGE
    }
  ]);
  
  const videoRef = useRef<HTMLVideoElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  const totals = recentMeals.reduce((acc, meal) => ({
    calories: acc.calories + meal.calories,
    proteins: acc.proteins + meal.proteins,
    carbs: acc.carbs + meal.carbs,
    fats: acc.fats + meal.fats,
    fibers: acc.fibers + (meal.fibers || 0),
    sugars: acc.sugars + (meal.sugars || 0),
    sugars_added: acc.sugars_added + (meal.sugars_added_g || 0),
    sodium: acc.sodium + (meal.sodium || 0),
    potassium: acc.potassium + (meal.potassium_mg || 0),
    magnesium: acc.magnesium + (meal.magnesium_mg || 0),
  }), { 
    calories: 0, proteins: 0, carbs: 0, fats: 0, 
    fibers: 0, sugars: 0, sugars_added: 0, sodium: 0, potassium: 0, magnesium: 0 
  });

  const goals = { 
    calories: 2500, proteins: 150, carbs: 300, fats: 80,
    added_sugars: 25, potassium: 3500, magnesium: 400, sodium: 2300 
  };

  const startCamera = async () => {
    try {
      if (stream) stream.getTracks().forEach(track => track.stop());
      const newStream = await navigator.mediaDevices.getUserMedia({ 
        video: { facingMode: cameraFacing } 
      });
      setStream(newStream);
      if (videoRef.current) videoRef.current.srcObject = newStream;
    } catch (err) { console.error("Camera error:", err); }
  };

  useEffect(() => {
    if (view === 'camera') startCamera();
    return () => { if (stream) stream.getTracks().forEach(track => track.stop()); };
  }, [view, cameraFacing]);

  const capturePhoto = () => {
    if (videoRef.current && canvasRef.current) {
      const context = canvasRef.current.getContext('2d');
      if (context) {
        canvasRef.current.width = videoRef.current.videoWidth;
        canvasRef.current.height = videoRef.current.videoHeight;
        context.drawImage(videoRef.current, 0, 0);
        const dataUrl = canvasRef.current.toDataURL('image/jpeg');
        setPhoto(dataUrl);
        processImage(dataUrl);
      }
    }
  };

  const processImage = async (imageSrc: string) => {
    setAnalyzing(true); setView('result'); setIsHistoricalView(false); setShowFallback(false);
    logStreakAction(ValidActionType.FOOD_SCAN);
    const base64 = imageSrc.split(',')[1];
    const data = await analyzeFoodImage(base64, language as 'en' | 'pt', scanMode, userInputText);
    
    if (data) {
      setResult(data);
      if (data.confidence_score && data.confidence_score < 0.8) {
        setShowFallback(true);
      }
    }
    setAnalyzing(false);
  };

  const saveMeal = () => {
    if (result) {
      const newMeal: LoggedMeal = {
        ...result, id: Math.random().toString(36).substr(2, 9),
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        imageUrl: photo || undefined
      };
      setRecentMeals([newMeal, ...recentMeals]);
      logStreakAction(ValidActionType.MEAL_CONFIRMATION);
      resetToDashboard();
    }
  };

  const resetToDashboard = () => { 
    setPhoto(null); 
    setResult(null); 
    setView('dashboard'); 
    setIsHistoricalView(false); 
    setUserInputText("");
    setShowFallback(false);
  };

  const viewMealDetails = (meal: LoggedMeal) => {
    setResult(meal);
    setPhoto(meal.imageUrl || null);
    setView('result');
    setIsHistoricalView(true);
    setShowFallback(false);
  };

  const deleteMeal = (id: string) => {
    if (window.confirm(t('confirmDelete'))) {
      setRecentMeals(prev => prev.filter(m => m.id !== id));
      if (view === 'result') resetToDashboard();
    }
  };

  return (
    <div className="flex flex-col min-h-full bg-background-dark text-white max-w-2xl mx-auto w-full pb-32 animate-in fade-in duration-500 relative">
      
      {view === 'dashboard' && (
        <div className="flex flex-col gap-8 px-4 py-8 relative h-full">
          {/* Calorie Card */}
          <div className="bg-[#151126] border border-border-dark rounded-[40px] p-10 shadow-2xl flex items-center justify-between relative overflow-hidden group">
            <div className="space-y-1 relative z-10">
              <h2 className="text-5xl font-black italic leading-none text-white tracking-tighter">
                {goals.calories}
              </h2>
              <p className="text-xs font-bold opacity-40 uppercase tracking-[0.2em] text-slate-300">
                {t('caloriesEaten')}
              </p>
            </div>
            <div className="relative z-10">
              <div className="size-24 rounded-full border-4 border-primary/20 flex items-center justify-center relative">
                 <div className="absolute inset-0 border-4 border-primary rounded-full shadow-[0_0_20px_rgba(119,52,218,0.4)]" />
                 <div className="flex flex-col items-center">
                    <span className="text-2xl font-black text-white">{totals.calories}</span>
                    <span className="text-[9px] font-bold text-slate-500">/ {goals.calories}</span>
                 </div>
              </div>
            </div>
          </div>

          {/* Macro Rings Grid */}
          <div className="grid grid-cols-3 gap-4">
            <div className="bg-[#151126] border border-border-dark rounded-[32px] p-5 shadow-lg">
              <MacroRing progress={(totals.proteins / goals.proteins) * 100} color="#7734da" label={t('proteins')} current={totals.proteins} goal={goals.proteins} icon="water_drop" />
            </div>
            <div className="bg-[#151126] border border-border-dark rounded-[32px] p-5 shadow-lg">
              <MacroRing progress={(totals.carbs / goals.carbs) * 100} color="#ff9f43" label={t('carbs')} current={totals.carbs} goal={goals.carbs} icon="bakery_dining" />
            </div>
            <div className="bg-[#151126] border border-border-dark rounded-[32px] p-5 shadow-lg">
              <MacroRing progress={(totals.fats / goals.fats) * 100} color="#00d4ff" label={t('fats')} current={totals.fats} goal={goals.fats} icon="opacity" />
            </div>
          </div>

          <section className="space-y-5">
            <h3 className="text-xs font-black text-slate-500 uppercase tracking-[0.2em] px-2">{t('recentlyUploaded')}</h3>
            <div className="space-y-4">
              {recentMeals.map((meal) => (
                <div key={meal.id} onClick={() => viewMealDetails(meal)} className="bg-[#151126] border border-border-dark rounded-[28px] p-5 flex gap-5 hover:border-primary/40 transition-all cursor-pointer shadow-xl group">
                  <div className="size-20 rounded-2xl overflow-hidden shrink-0 border border-white/5">
                    <img src={meal.imageUrl || 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=200&h=200&fit=crop'} alt={meal.food_name} className="w-full h-full object-cover group-hover:scale-105 transition-transform" />
                  </div>
                  <div className="flex-1 min-w-0 flex flex-col justify-between py-1">
                    <h4 className="font-bold text-white text-lg truncate tracking-tight">{meal.food_name}</h4>
                    <p className="text-lg font-black text-white italic">🔥 {meal.calories} <span className="text-[10px] font-bold text-slate-500 uppercase not-italic">Kcal</span></p>
                  </div>
                </div>
              ))}
            </div>
          </section>

          {/* BOTÃO "+" (FAB) - DESIGN PREMIUM E POSICIONAMENTO PARA DENTRO NO MOBILE */}
          <button 
            onClick={() => setView('camera')} 
            className="fixed bottom-10 right-10 md:bottom-12 md:right-12 size-16 md:size-20 rounded-full bg-gradient-to-br from-primary to-[#9333ea] text-white shadow-[0_15px_35px_rgba(119,52,218,0.5)] flex items-center justify-center active:scale-90 hover:scale-110 transition-all z-[200] group border-2 border-white/20 cursor-pointer backdrop-blur-md"
            aria-label="Abrir Câmera"
          >
            <span className="material-symbols-outlined text-3xl md:text-4xl font-black group-hover:rotate-90 transition-transform duration-300">add</span>
          </button>
        </div>
      )}

      {view === 'camera' && (
        <div className="fixed inset-0 z-[210] flex flex-col bg-black overflow-hidden">
           {/* Header Flutuante */}
           <header className="p-6 flex justify-between items-center z-30 relative">
              <button onClick={resetToDashboard} className="size-12 rounded-full bg-white/10 backdrop-blur-xl flex items-center justify-center text-white active:scale-90 transition-all border border-white/10">
                 <span className="material-symbols-outlined">close</span>
              </button>
              <div className="bg-white/10 backdrop-blur-xl px-4 py-2 rounded-full border border-white/10">
                 <h3 className="text-[10px] font-black italic text-white uppercase tracking-[0.3em]">IA Vision Scan</h3>
              </div>
              <div className="size-12" />
           </header>
           
           <div className="flex-1 relative">
              <video ref={videoRef} autoPlay playsInline className="w-full h-full object-cover" />
              
              {/* CAMPO DE TEXTO NO TOPO - REPOSICIONADO PARA MELHOR VISÃO */}
              {scanMode === ScanMode.TEXT_IMAGE && (
                <div className="absolute top-[6%] left-1/2 -translate-x-1/2 w-[92%] md:w-[80%] z-20 animate-in fade-in slide-in-from-top-4 duration-500">
                   <div className="bg-black/60 backdrop-blur-3xl border border-white/10 p-5 rounded-[32px] shadow-2xl">
                      <p className="text-[10px] font-black text-primary uppercase tracking-[0.2em] mb-2 px-1">O que você está comendo?</p>
                      <input 
                        type="text" 
                        value={userInputText}
                        onChange={(e) => setUserInputText(e.target.value)}
                        placeholder="Ex: Arroz, feijão e frango..."
                        className="w-full bg-white/10 border-none rounded-2xl px-5 py-4 text-white placeholder-white/30 text-sm focus:ring-2 focus:ring-primary outline-none transition-all"
                      />
                   </div>
                </div>
              )}

              {/* Guia Visual do Scanner */}
              <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                 <div className={`transition-all duration-700 ease-in-out border-2 border-white/30 rounded-[48px] flex items-center justify-center ${
                   scanMode === ScanMode.BARCODE ? 'w-[75%] h-24' : scanMode === ScanMode.NUTRITION_LABEL ? 'w-[80%] h-[60%]' : 'size-72 md:size-96'
                 }`}>
                    <div className="size-full bg-white/5 backdrop-blur-[2px] rounded-[48px] border border-white/5" />
                    <div className="absolute top-0 left-0 size-8 border-t-4 border-l-4 border-primary rounded-tl-[48px]" />
                    <div className="absolute top-0 right-0 size-8 border-t-4 border-r-4 border-primary rounded-tr-[48px]" />
                    <div className="absolute bottom-0 left-0 size-8 border-b-4 border-l-4 border-primary rounded-bl-[48px]" />
                    <div className="absolute bottom-0 right-0 size-8 border-b-4 border-r-4 border-primary rounded-br-[48px]" />
                 </div>
              </div>
           </div>

           <footer className="p-10 pb-16 flex flex-col gap-8 bg-gradient-to-t from-black via-black/90 to-transparent relative z-30">
              {/* SELEÇÃO DE MODOS SIMPLIFICADA */}
              <div className="flex justify-center items-center gap-4 md:gap-8 overflow-x-auto pb-2 no-scrollbar">
                 {[
                   { mode: ScanMode.BARCODE, icon: 'barcode_scanner', label: 'Barras' },
                   { mode: ScanMode.PHOTO_ONLY, icon: 'photo_camera', label: 'Foto' }, 
                   { mode: ScanMode.TEXT_IMAGE, icon: 'image_search', label: 'Foto + Texto' },
                   { mode: ScanMode.NUTRITION_LABEL, icon: 'nutrition', label: 'Rótulo' }
                 ].map((item) => (
                   <button 
                     key={item.mode}
                     onClick={() => setScanMode(item.mode)}
                     className={`flex flex-col items-center gap-2 transition-all duration-500 shrink-0 ${scanMode === item.mode ? 'opacity-100 scale-110' : 'opacity-40 grayscale hover:opacity-70'}`}
                   >
                      <div className={`size-12 md:size-14 rounded-2xl flex items-center justify-center transition-all ${scanMode === item.mode ? 'bg-primary text-white shadow-[0_0_25px_rgba(119,52,218,0.5)]' : 'bg-white/10 text-slate-400 border border-white/5'}`}>
                         <span className="material-symbols-outlined text-xl md:text-2xl">{item.icon}</span>
                      </div>
                      <span className="text-[8px] md:text-[9px] font-black uppercase tracking-widest text-white whitespace-nowrap">{item.label}</span>
                   </button>
                 ))}
              </div>

              {/* Ação Principal de Captura */}
              <div className="flex justify-center items-center gap-12">
                <button onClick={() => setCameraFacing(prev => prev === 'user' ? 'environment' : 'user')} className="size-12 rounded-full bg-white/10 flex items-center justify-center text-white active:scale-90 border border-white/5">
                   <span className="material-symbols-outlined text-xl">flip_camera_ios</span>
                </button>
                
                <button onClick={capturePhoto} className="size-24 rounded-full bg-white p-2 flex items-center justify-center active:scale-90 transition-all shadow-[0_0_60px_rgba(255,255,255,0.2)] border-8 border-white/20 group">
                   <div className="size-full rounded-full border-2 border-black/10 bg-white flex items-center justify-center">
                      <div className="size-14 rounded-full border-4 border-primary/20 group-active:scale-125 transition-transform" />
                   </div>
                </button>
                
                <div className="size-12" />
              </div>
           </footer>
        </div>
      )}

      {/* RESULTADO */}
      {view === 'result' && result && (
        <div className="fixed inset-0 z-[220] bg-background-dark overflow-y-auto p-6 space-y-8 pb-32">
           <header className="flex justify-between items-center">
              <button onClick={resetToDashboard} className="size-10 rounded-full bg-white/5 flex items-center justify-center text-slate-500 hover:text-white transition-colors">
                 <span className="material-symbols-outlined">arrow_back</span>
              </button>
              <h3 className="font-black text-white italic uppercase tracking-widest">Relatório IA</h3>
              <div className="size-10" />
           </header>

           <div className="bg-[#151126] border border-border-dark p-10 rounded-[48px] space-y-10 shadow-2xl relative overflow-hidden">
              <div className="absolute top-4 right-10 bg-primary/10 border border-primary/20 px-4 py-1.5 rounded-full flex items-center gap-2">
                 <span className="material-symbols-outlined text-[14px] text-primary">
                    {scanMode === ScanMode.BARCODE ? 'barcode_scanner' : scanMode === ScanMode.NUTRITION_LABEL ? 'nutrition' : scanMode === ScanMode.PHOTO_ONLY ? 'photo_camera' : 'image_search'}
                 </span>
                 <span className="text-[9px] font-black text-primary uppercase tracking-widest">{scanMode === ScanMode.PHOTO_ONLY ? 'FOTO' : scanMode}</span>
              </div>

              <div className="pt-4">
                 <h4 className="text-4xl font-black italic text-white tracking-tighter leading-tight mb-2">{result.food_name}</h4>
                 <p className="text-[10px] font-bold text-slate-500 uppercase tracking-[0.3em]">{result.portion_estimate}</p>
              </div>

              <div className="grid grid-cols-2 gap-6">
                 <div className="bg-surface-dark/50 border border-border-dark p-8 rounded-[32px] flex flex-col justify-center shadow-inner">
                    <p className="text-5xl font-black text-white leading-none italic tracking-tighter">{result.calories}</p>
                    <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest mt-2">Kcal Totais</p>
                 </div>
                 <div className="bg-surface-dark/50 border border-border-dark p-8 rounded-[32px] flex flex-col justify-center shadow-inner">
                    <p className="text-5xl font-black text-primary leading-none italic tracking-tighter">{result.proteins}g</p>
                    <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest mt-2">Proteína</p>
                 </div>
              </div>

              <div className="space-y-4">
                 <button onClick={saveMeal} className="w-full py-6 bg-primary text-white rounded-[32px] font-black text-lg uppercase italic tracking-widest shadow-xl shadow-primary/30 active:scale-[0.98] transition-all border border-white/10">
                     {t('saveLog')}
                 </button>
              </div>
           </div>
        </div>
      )}

      <canvas ref={canvasRef} className="hidden" />
    </div>
  );
};
