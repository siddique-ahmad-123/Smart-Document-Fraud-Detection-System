export interface AnalysisResponse {
  fraud: boolean;
  score: number;
  risk: string;
  reasons: string[];
  details: {
    keyword_score: number;
    pattern_score: number;
    date_score: number;
    ocr_score: number;
  };
}

export interface AnalysisRecord {
  id: number;
  inputText: string | null;
  fileName: string | null;
  fraud: boolean;
  score: number;
  risk: string;
  reasons: string;
  analyzedAt: string;
}
