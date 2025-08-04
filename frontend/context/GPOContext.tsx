import { createContext, ReactNode, useState } from 'react';
import { GPO } from '../types/gpo';

interface GPOContextProps {
  gpos: GPO[];
  addGPO: (gpo: GPO) => void;
}

export const GPOContext = createContext<GPOContextProps | undefined>(undefined);

export const GPOProvider = ({ children }: { children: ReactNode }) => {
  const [gpos, setGpos] = useState<GPO[]>([]);

  const addGPO = (gpo: GPO) => {
    setGpos((prev) => [...prev, gpo]);
  };

  return (
    <GPOContext.Provider value={{ gpos, addGPO }}>
      {children}
    </GPOContext.Provider>
  );
};