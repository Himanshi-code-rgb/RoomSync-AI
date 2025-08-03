"use client";

import { createContext, useContext, useEffect, useState } from "react";
import { Login } from "./Login";
import { Signup } from "./Signup";

interface User {
  id: number;
  email: string;
  name: string;
}

interface AuthContextType {
  user: User | null;
  token: string | null;
  login: (token: string, user: User) => void;
  logout: () => void;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
}

interface AuthProviderProps {
  children: React.ReactNode;
}

export function AuthProvider({ children }: AuthProviderProps) {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [showAuth, setShowAuth] = useState(false);
  const [isLogin, setIsLogin] = useState(true);

  useEffect(() => {
    // Check for stored token on mount
    const storedToken = localStorage.getItem("auth_token");
    const storedUser = localStorage.getItem("auth_user");
    
    if (storedToken && storedUser) {
      setToken(storedToken);
      setUser(JSON.parse(storedUser));
    } else {
      setShowAuth(true);
    }
  }, []);

  const login = (newToken: string, newUser: User) => {
    setToken(newToken);
    setUser(newUser);
    setShowAuth(false);
    localStorage.setItem("auth_token", newToken);
    localStorage.setItem("auth_user", JSON.stringify(newUser));
  };

  const logout = () => {
    setToken(null);
    setUser(null);
    setShowAuth(true);
    localStorage.removeItem("auth_token");
    localStorage.removeItem("auth_user");
  };

  const handleLoginSuccess = (newToken: string, newUser: User) => {
    login(newToken, newUser);
  };

  const handleSignupSuccess = (newToken: string, newUser: User) => {
    login(newToken, newUser);
  };

  const switchToSignup = () => setIsLogin(false);
  const switchToLogin = () => setIsLogin(true);

  const value = {
    user,
    token,
    login,
    logout,
    isAuthenticated: !!user && !!token,
  };

  if (showAuth) {
    return (
      <AuthContext.Provider value={value}>
        <div className="min-h-screen flex items-center justify-center p-4">
          {isLogin ? (
            <Login onLoginSuccess={handleLoginSuccess} onSwitchToSignup={switchToSignup} />
          ) : (
            <Signup onSignupSuccess={handleSignupSuccess} onSwitchToLogin={switchToLogin} />
          )}
        </div>
      </AuthContext.Provider>
    );
  }

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
} 