/** Tipe bersama — mirror skema backend (app/schemas). */

export type Direction = "latin_to_aksara" | "aksara_to_latin";

export interface TransliterateRequest {
  text: string;
  direction: Direction;
  include_sandhangan: boolean;
}

export interface TransliterateData {
  original: string;
  aksara: string | null;
  latin: string | null;
  rules_applied: string[];
  segments: Array<{ source: string; output: string; explanation: string }>;
  ambiguities: Array<{ source: string; message: string; suggestions: string[] }>;
}

export interface TransliterateResponse {
  status: string;
  data: TransliterateData;
}

export interface KawruhItem {
  id: number;
  ngoko: string;
  krama_lugu: string | null;
  krama_inggil: string | null;
  bahasa_indonesia: string;
  kelas_kata: string | null;
  contoh_ukara: string | null;
  status: "draft" | "review" | "published";
}

export interface KawruhSearchResponse {
  status: string;
  total: number;
  page: number;
  limit: number;
  has_next: boolean;
  data: KawruhItem[];
}

export type BasaLevel = "ngoko" | "krama_lugu" | "krama_inggil";

export interface CorrectionContext {
  speaker: "self" | "younger" | "peer" | "respected";
  listener: "younger" | "peer" | "respected";
  subject: "speaker" | "listener" | "other" | "respected";
  dialect: "standard" | "ngapak" | "jawa_timuran";
}

export interface WordChange {
  original: string;
  replacement: string;
  source_level: string;
  target_level: string;
  meaning: string;
}

export interface CorrectionResponse {
  status: string;
  original: string;
  corrected: string;
  target_level: BasaLevel;
  changes: WordChange[];
  context: CorrectionContext;
  morphology: Array<{ word: string; base: string; affix: string; position: string }>;
  dialect_changes: Array<{ original: string; normalized: string; dialect: string }>;
  note: string;
}

export type ParibasanKategori = "paribasan" | "bebasan" | "saloka";

export interface ParibasanItem {
  id: number;
  teks: string;
  tegese: string;
  kategori: ParibasanKategori;
  padanan_indonesia: string | null;
  status: "draft" | "review" | "published";
}

export interface ParibasanListResponse {
  status: string;
  total: number;
  page: number;
  limit: number;
  has_next: boolean;
  data: ParibasanItem[];
}

export interface MacapatCheckRequest {
  nama_tembang: string;
  lirik: string[];
}

export interface GatraAnalysis {
  gatra: number;
  text: string;
  target_wilangan: number | null;
  actual_wilangan: number;
  target_lagu: string | null;
  actual_lagu: string;
  valid: boolean;
  wanda: string[];
  problem_wanda: number[];
  suggestion?: string;
}

export interface MacapatCheckResponse {
  status: string;
  nama_tembang: string;
  is_valid: boolean;
  analysis: GatraAnalysis[];
  errors: string[];
}

export interface ApiErrorBody {
  detail?: string;
  message?: string;
}

export interface ChatMessage {
  role: "system" | "user" | "assistant";
  content: string;
}

export interface ChatRequest {
  messages: ChatMessage[];
  model?: string;
  temperature?: number;
  max_tokens?: number;
}

export interface ChatData {
  model: string;
  answer: string;
  sources: KnowledgeSource[];
}

export interface KnowledgeSource {
  category: string;
  title: string;
  content: string;
  score: number;
  citation: string;
}

export interface ChatResponse {
  status: string;
  data: ChatData;
}

export interface ModelsResponse {
  status: string;
  data: string[];
}

export interface SanskritItem {
  id: number;
  devanagari: string;
  iast: string;
  latin: string;
  arti_indonesia: string;
  serapan_jawa: string;
  kategori: string;
  kelas_kata: string;
  akar_kata: string;
  contoh_kalimat: string;
}

export interface SanskritSearchResponse {
  status: string;
  total: number;
  page: number;
  limit: number;
  has_next: boolean;
  data: SanskritItem[];
}

export interface SanskritCategoryItem {
  name: string;
  count: number;
}

export interface SanskritCategoriesResponse {
  status: string;
  total_entries: number;
  categories: SanskritCategoryItem[];
  word_classes: string[];
}

export interface SanskritDetailResponse {
  status: string;
  data: SanskritItem;
}
