import { GPO } from '../types/gpo';

/**
 * Convert a GPO object into a human readable string.
 */
export function formatGPO(gpo: GPO): string {
  return JSON.stringify(gpo.policy, null, 2);
}