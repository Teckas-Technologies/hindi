import axios from 'axios';
import type { ApiResponse, CheckResponse, TransliterationResponse, User, Document } from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// API client functions
export const apiClient = {
  // Authentication
  auth: {
    signup: async (email: string, password: string, name?: string): Promise<ApiResponse<{ user: User; token: string }>> => {
      const response = await api.post('/api/auth/signup', { email, password, name });
      return response.data;
    },
    login: async (email: string, password: string): Promise<ApiResponse<{ user: User; token: string }>> => {
      const response = await api.post('/api/auth/login', { email, password });
      return response.data;
    },
    me: async (): Promise<ApiResponse<User>> => {
      const response = await api.get('/api/auth/me');
      return response.data;
    },
    logout: async (): Promise<void> => {
      localStorage.removeItem('token');
    },
  },

  // Grammar checking
  check: {
    grammar: async (text: string): Promise<ApiResponse<CheckResponse>> => {
      const response = await api.post('/api/check/grammar', { text, language: 'hindi' });
      return response.data;
    },
  },

  // Transliteration
  transliterate: async (text: string): Promise<ApiResponse<TransliterationResponse>> => {
    const response = await api.post('/api/transliterate', {
      text,
      from: 'roman',
      to: 'devanagari'
    });
    return response.data;
  },

  // Documents
  documents: {
    list: async (): Promise<ApiResponse<Document[]>> => {
      const response = await api.get('/api/documents');
      return response.data;
    },
    get: async (id: string): Promise<ApiResponse<Document>> => {
      const response = await api.get(`/api/documents/${id}`);
      return response.data;
    },
    create: async (title: string, content: string): Promise<ApiResponse<Document>> => {
      const response = await api.post('/api/documents', { title, content });
      return response.data;
    },
    update: async (id: string, title: string, content: string): Promise<ApiResponse<Document>> => {
      const response = await api.put(`/api/documents/${id}`, { title, content });
      return response.data;
    },
    delete: async (id: string): Promise<ApiResponse<void>> => {
      const response = await api.delete(`/api/documents/${id}`);
      return response.data;
    },
  },

  // Subscription
  subscription: {
    status: async (): Promise<ApiResponse<any>> => {
      const response = await api.get('/api/subscription/status');
      return response.data;
    },
    checkout: async (plan: string): Promise<ApiResponse<any>> => {
      const response = await api.post('/api/subscription/checkout', { plan });
      return response.data;
    },
    cancel: async (): Promise<ApiResponse<void>> => {
      const response = await api.post('/api/subscription/cancel');
      return response.data;
    },
  },
};

export default apiClient;
