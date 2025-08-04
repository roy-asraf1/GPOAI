export interface MergeRequest {
  gpo1: Record<string, any>;
  gpo2: Record<string, any>;
}

export interface MergeResponse {
  merged: Record<string, any>;
}