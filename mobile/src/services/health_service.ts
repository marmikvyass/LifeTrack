import { apiRequest } from "./api_service";
import { API_ENDPOINTS } from "../constants/api";

export async function checkBackendHealth() {
  return apiRequest(API_ENDPOINTS.health);
}