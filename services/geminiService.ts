
import { GoogleGenAI, Type } from "@google/genai";
import { WorkoutLog } from "../types.ts";

const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });

export enum ScanMode {
  BARCODE = "BARCODE",
  TEXT_IMAGE = "TEXT_IMAGE",
  PHOTO_ONLY = "PHOTO_ONLY",
  NUTRITION_LABEL = "NUTRITION_LABEL"
}

export interface FoodAnalysis {
  food_name: string;
  calories: number;
  proteins: number;
  carbs: number;
  fats: number;
  fibers: number;
  sodium: number;
  sugars: number;
  sugars_added_g: number;
  potassium_mg: number;
  magnesium_mg: number;
  vitamins_minerals: string;
  preparation_style: string;
  portion_estimate: string;
  confidence_score?: number;
  estimation_uncertainty_pct?: number;
  source?: ScanMode;
}

export const getWorkoutInsights = async (logs: WorkoutLog[], language: 'en' | 'pt'): Promise<string> => {
  const model = 'gemini-3-flash-preview';
  const logSummary = logs.map(l => `${l.exercise}: ${l.weight}kg x ${l.reps}`).join(", ");
  const langInstruction = language === 'pt' 
    ? "Responda obrigatoriamente em Português do Brasil." 
    : "Respond strictly in English.";

  const prompt = `Based on these recent workout logs: ${logSummary}. 
  Provide a brief, 2-sentence professional coaching advice for the next session. 
  Focus on progressive overload or recovery. Keep it encouraging.
  ${langInstruction}`;

  try {
    const response = await ai.models.generateContent({
      model,
      contents: prompt,
    });
    return response.text || (language === 'pt' ? "Continue o bom trabalho!" : "Keep up the great work!");
  } catch (error) {
    console.error("Gemini Error:", error);
    return language === 'pt' ? "Analisando seu desempenho..." : "Analyzing your performance...";
  }
};

export const analyzeFoodImage = async (
  base64Image: string, 
  language: 'en' | 'pt',
  mode: ScanMode = ScanMode.TEXT_IMAGE,
  userInputText: string = ""
): Promise<FoodAnalysis | null> => {
  const model = 'gemini-3-flash-preview';
  const langPrompt = language === 'pt' ? "Responda em Português." : "Respond in English.";

  let pipelineInstruction = "";

  switch (mode) {
    case ScanMode.BARCODE:
      pipelineInstruction = `PIPELINE: BARCODE SCANNING. 
      Identify the product from the barcode in the image. Consult validated databases.`;
      break;
    case ScanMode.NUTRITION_LABEL:
      pipelineInstruction = `PIPELINE: NUTRITION LABEL OCR. 
      Focus exclusively on the nutritional table in the image. Perform structured OCR.`;
      break;
    case ScanMode.PHOTO_ONLY:
      pipelineInstruction = `PIPELINE: COMPUTER VISION ONLY. 
      Identify all food items visually. Estimate volume and density. 
      Be extremely precise with portion sizes based on plate/cutlery scale.`;
      break;
    case ScanMode.TEXT_IMAGE:
    default:
      pipelineInstruction = `PIPELINE: TEXT + IMAGE FUSION. 
      User context: "${userInputText}". 
      Use the text to refine image analysis (e.g., if user says "diet coke", trust text over visual similarity).`;
      break;
  }

  const prompt = `Act as a high-precision nutritional AI engine.
  ${pipelineInstruction}
  
  Provide: Calories, Proteins, Carbs, Fats, Fiber, Sodium, Potassium, Magnesium, Total Sugars, and Added Sugars.
  
  Return a structured JSON with: food_name, calories, proteins, carbs, fats, fibers, sodium, sugars, sugars_added_g, potassium_mg, magnesium_mg, vitamins_minerals, preparation_style, portion_estimate, confidence_score (0-1), and estimation_uncertainty_pct.
  ${langPrompt}`;

  try {
    const response = await ai.models.generateContent({
      model,
      contents: {
        parts: [
          {
            inlineData: {
              mimeType: "image/jpeg",
              data: base64Image
            }
          },
          { text: prompt }
        ]
      },
      config: {
        responseMimeType: "application/json",
        responseSchema: {
          type: Type.OBJECT,
          properties: {
            food_name: { type: Type.STRING },
            calories: { type: Type.NUMBER },
            proteins: { type: Type.NUMBER },
            carbs: { type: Type.NUMBER },
            fats: { type: Type.NUMBER },
            fibers: { type: Type.NUMBER },
            sodium: { type: Type.NUMBER },
            sugars: { type: Type.NUMBER },
            sugars_added_g: { type: Type.NUMBER },
            potassium_mg: { type: Type.NUMBER },
            magnesium_mg: { type: Type.NUMBER },
            vitamins_minerals: { type: Type.STRING },
            preparation_style: { type: Type.STRING },
            portion_estimate: { type: Type.STRING },
            confidence_score: { type: Type.NUMBER },
            estimation_uncertainty_pct: { type: Type.NUMBER }
          },
          required: ["food_name", "calories", "proteins", "carbs", "fats", "sugars_added_g", "potassium_mg", "magnesium_mg"]
        }
      }
    });

    const result = JSON.parse(response.text || "{}");
    return { ...result, source: mode } as FoodAnalysis;
  } catch (error) {
    console.error("Food Analysis Error:", error);
    return null;
  }
};
