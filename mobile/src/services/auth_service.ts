import { apiRequest } from "./api_service";
import { API_ENDPOINTS } from "../constants/api";
import type {
  UserRegister,
  UserLogin,
  UserResponse,
  TokenResponse,
} from "../types/auth";

export async function registerUser(
  userData: UserRegister
): Promise<UserResponse> {
  return apiRequest<UserResponse>(API_ENDPOINTS.register, {
    method: "POST",
    body: userData,
  });
}

export async function loginUser(
  credentials: UserLogin
): Promise<TokenResponse> {
  return apiRequest<TokenResponse>(API_ENDPOINTS.login, {
    method: "POST",
    body: credentials,
  });
}

export async function getCurrentUser(
  token: string
): Promise<UserResponse> {
  return apiRequest<UserResponse>(API_ENDPOINTS.me, {
    method: "GET",
    token,
  });
}