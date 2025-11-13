// User types
export interface User {
  id: string;
  email: string;
  name?: string;
  subscriptionTier: 'free' | 'pro' | 'premium';
  wordsUsedThisMonth: number;
  createdAt: Date;
}

// Grammar checking types
export interface GrammarError {
  id: string;
  type: 'grammar' | 'spelling' | 'style';
  message: string;
  offset: number;
  length: number;
  suggestions: string[];
  rule?: string;
  explanation?: string;
}

export interface CheckResponse {
  errors: GrammarError[];
  wordCount: number;
  processingTime: number;
}

// Transliteration types
export interface TransliterationRequest {
  text: string;
  from: 'roman';
  to: 'devanagari';
}

export interface TransliterationResponse {
  transliterated: string;
  alternatives?: string[];
}

// Document types
export interface Document {
  id: string;
  userId: string;
  title: string;
  content: string;
  wordCount: number;
  createdAt: Date;
  updatedAt: Date;
}

// Subscription types
export interface Subscription {
  id: string;
  userId: string;
  plan: 'pro' | 'premium' | 'lifetime';
  status: 'active' | 'cancelled' | 'expired';
  startedAt: Date;
  expiresAt?: Date;
}

// API Response types
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
  message?: string;
}
