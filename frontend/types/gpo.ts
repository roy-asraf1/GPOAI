export interface GPO {
  id: string;
  name: string;
  description?: string;
  policy: Record<string, any>;
  active: boolean;
}