import { useState } from 'react';
import api from '../utils/api';
import JsonViewer from '../components/JsonViewer';

export default function MergeGPOs() {
  const [gpo1Text, setGpo1Text] = useState('');
  const [gpo2Text, setGpo2Text] = useState('');
  const [merged, setMerged] = useState<any | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleMerge = async () => {
    setError('');
    setMerged(null);
    setLoading(true);
    try {
      const gpo1 = JSON.parse(gpo1Text);
      const gpo2 = JSON.parse(gpo2Text);
      const { data } = await api.post('/gpo/merge', { gpo1, gpo2 });
      setMerged(data.merged);
    } catch (err: any) {
      if (err instanceof SyntaxError) {
        setError('Invalid JSON input');
      } else {
        setError(err?.response?.data?.detail || 'Merge failed');
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Merge GPOs</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="block font-medium mb-1">GPO 1 JSON</label>
          <textarea
            value={gpo1Text}
            onChange={(e) => setGpo1Text(e.target.value)}
            rows={8}
            className="w-full p-2 border rounded"
          ></textarea>
        </div>
        <div>
          <label className="block font-medium mb-1">GPO 2 JSON</label>
          <textarea
            value={gpo2Text}
            onChange={(e) => setGpo2Text(e.target.value)}
            rows={8}
            className="w-full p-2 border rounded"
          ></textarea>
        </div>
      </div>
      <button
        onClick={handleMerge}
        className="px-4 py-2 bg-blue-600 text-white rounded"
        disabled={loading}
      >
        {loading ? 'Merging...' : 'Merge'}
      </button>
      {error && <p className="text-red-600">{error}</p>}
      {merged && (
        <div>
          <h2 className="font-medium mt-4">Merged GPO</h2>
          <JsonViewer data={merged} />
        </div>
      )}
    </div>
  );
}