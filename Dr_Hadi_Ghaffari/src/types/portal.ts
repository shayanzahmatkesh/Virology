/**
 * Medical Virology Portal — Core TypeScript Data Contracts
 * Describes the module catalog, bilingual sections, interactive quiz bank,
 * and 16-session mindmap schema used across the portal and Python exporters.
 */

export type LangMode = 'fa' | 'en' | 'bilingual';
export type ThemeMode = 'light' | 'dark' | 'auto';
export type ExportFormat = 'png' | 'pdf' | 'docx';
export type QuizSource = 'prof' | 'authored';

export interface BilingualText {
  fa: string;
  en: string;
}

export interface FigureItem {
  src: string;
  tagFa: string;
  tagEn: string;
  captionFa: string;
  captionEn: string;
}

export interface QuizQuestion {
  id: string;
  source: QuizSource;
  sectionId: string;
  stemFa: string;
  stemEn: string;
  options: BilingualText[];
  correctIndex: number;
  rationaleFa: string;
  rationaleEn: string;
}

export interface MindmapBranch {
  color: string;
  titleFa: string;
  titleEn: string;
  items: BilingualText[];
}

export interface SessionMindmap {
  id: string;
  fileKey: string;
  order: number;
  titleFa: string;
  titleEn: string;
  subtitleFa: string;
  subtitleEn: string;
  branches: MindmapBranch[];
}

export interface ModuleCatalogEntry {
  id: string;
  order: number;
  icon: string;
  titleFa: string;
  titleEn: string;
  descFa: string;
  descEn: string;
  summaryTitleFa: string;
  summaryTitleEn: string;
  chapterCount: number;
  quizCount: number;
  loaded: boolean;
  dataFile: string;
}
