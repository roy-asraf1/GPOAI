import { FC } from 'react';

interface Props {
  data: any;
}

const JsonViewer: FC<Props> = ({ data }) => {
  return (
    <pre className="bg-gray-100 p-4 rounded overflow-auto text-sm">
      {JSON.stringify(data, null, 2)}
    </pre>
  );
};

export default JsonViewer;