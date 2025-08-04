import { FC, ReactNode } from 'react';

interface Props {
  type: 'error' | 'info' | 'success';
  children: ReactNode;
}

const colors: Record<string, string> = {
  error: 'bg-red-100 text-red-800',
  info: 'bg-blue-100 text-blue-800',
  success: 'bg-green-100 text-green-800',
};

const AlertBox: FC<Props> = ({ type, children }) => {
  return (
    <div className={`${colors[type]} p-3 rounded`}>{children}</div>
  );
};

export default AlertBox;