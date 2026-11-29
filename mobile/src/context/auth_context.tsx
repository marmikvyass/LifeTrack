
import {
  createContext,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from "react";

import type { UserResponse } from "@/types/auth";
import { loginUser, getCurrentUser } from "@/services/auth_service";
import {
  getToken,
  saveToken,
  removeToken,
} from "@/services/token_service";

type AuthContextType = {
  user: UserResponse | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  signOut: () => Promise<void>;
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserResponse | null>(null);
  const [loading, setLoading] = useState(true);

  // Restore the session when the app starts.
  useEffect(() => {
    const restoreSession = async () => {
      try {
        const token = await getToken();

        if (!token) return;

        const currentUser = await getCurrentUser(token);
        setUser(currentUser);
      } catch {
        await removeToken();
        setUser(null);
      } finally {
        setLoading(false);
      }
    };

    restoreSession();
  }, []);

  const login = async (email: string, password: string) => {
    const tokenResponse = await loginUser({ email, password });

    await saveToken(tokenResponse.access_token);

    try {
      const currentUser = await getCurrentUser(tokenResponse.access_token);
      setUser(currentUser);
    } catch (error) {
      await removeToken();
      throw error;
    }
  };

  const signOut = async () => {
    await removeToken();
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, loading, login, signOut }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);

  if (!context) {
    throw new Error("useAuth must be used inside AuthProvider");
  }

  return context;
}
