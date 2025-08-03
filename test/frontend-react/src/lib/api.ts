import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface VoiceSurveyResponse {
  question: string;
  options: string[];
}

export interface UserProfile {
  id: string;
  name: string;
  email: string;
  phone?: string;
  sleep_time?: string;
  social_level?: string;
  work_hours?: string;
  cleanliness?: string;
  pets?: string;
  budget_min?: number;
  budget_max?: number;
  move_in_date?: string;
  lease_duration?: number;
  room_type_preference?: string;
  floor_preference?: string;
  window_preference?: string;
  created_at: string;
  voice_conversation_id?: string;
  voice_data?: string;
}

export interface Match {
  id: number;
  user_id: number;
  matched_user_id: number;
  room_id?: number;
  compatibility_score: number;
  match_reason?: string;
  match_status: string;
  sleep_compatibility?: number | null;
  social_compatibility?: number | null;
  work_compatibility?: number | null;
  cleanliness_compatibility?: number | null;
  pets_compatibility?: number | null;
  created_at: string;
  matched_user?: UserProfile;
  room?: any;
}

export interface AdminStats {
  user_statistics: {
    total_users: number;
    users_with_voice_data: number;
    voice_adoption_rate: number;
  };
  room_statistics: any;
  match_statistics: {
    total_matches: number;
    accepted_matches: number;
    pending_matches: number;
    rejected_matches: number;
    acceptance_rate: number;
    average_compatibility_score: number;
  };
  feedback_statistics: {
    total_feedback: number;
    average_rating: number;
  };
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user_id: number;
  user_email: string;
  user_name: string;
}

export const apiClient = {
  // Health check
  checkHealth: async (): Promise<boolean> => {
    try {
      await api.get('/health');
      return true;
    } catch {
      return false;
    }
  },

  // Authentication
  login: async (email: string, password: string): Promise<AuthResponse> => {
    const response = await api.post('/auth/login', { email, password });
    return response.data;
  },

  signup: async (name: string, email: string, password: string, phone?: string): Promise<AuthResponse> => {
    const response = await api.post('/auth/signup', { name, email, password, phone });
    return response.data;
  },

  getCurrentUser: async (token: string): Promise<UserProfile> => {
    const response = await api.get('/auth/me', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
    return response.data;
  },

  // Voice survey
  getVoiceSurvey: async (): Promise<VoiceSurveyResponse[]> => {
    const response = await api.get('/voice-survey');
    return response.data;
  },

  // User management
  createUser: async (userData: Record<string, unknown>): Promise<UserProfile> => {
    const response = await api.post('/users/submit-profile', userData);
    return response.data;
  },

  getUser: async (userId: string): Promise<UserProfile> => {
    const response = await api.get(`/users/${userId}`);
    return response.data;
  },

  updateUser: async (userId: string, userData: Record<string, unknown>): Promise<UserProfile> => {
    const response = await api.put(`/users/${userId}`, userData);
    return response.data;
  },

  // Matching
  findMatches: async (userId: string): Promise<Match[]> => {
    const response = await api.get(`/matches/match-result/${userId}`);
    return response.data;
  },

  acceptMatch: async (matchId: string): Promise<void> => {
    await api.post(`/matches/${matchId}/accept`);
  },

  declineMatch: async (matchId: string): Promise<void> => {
    await api.post(`/matches/${matchId}/decline`);
  },

    // Admin
  getAdminStats: async (): Promise<AdminStats> => {
    const response = await api.get('/admin/statistics', {
      headers: {
        'X-API-Key': 'admin-secret-key-2024'
      }
    });
    return response.data;
  },

  getAllUsers: async (): Promise<UserProfile[]> => {
    const response = await api.get('/admin/users', {
      headers: {
        'X-API-Key': 'admin-secret-key-2024'
      }
    });
    return response.data;
  },

  getAllMatches: async (): Promise<Match[]> => {
    const response = await api.get('/admin/matches', {
      headers: {
        'X-API-Key': 'admin-secret-key-2024'
      }
    });
    return response.data;
  },
};

export default apiClient; 