import { FC } from 'react';
import { GPO } from '../types/gpo';

interface Props {
  gpo: GPO;
}

const GPOCard: FC<Props> = ({ gpo }) => {
  return (
    <div className="border rounded p-4 shadow-sm">
      <h3 className="font-bold text-lg">{gpo.name}</h3>
      {gpo.description && <p className="text-sm text-gray-600">{gpo.description}</p>}
      <p className="mt-2 text-xs">Status: {gpo.active ? 'Active' : 'Inactive'}</p>
    </div>
  );
};

export default GPOCard;