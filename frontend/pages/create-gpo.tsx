import { useState } from 'react';
import PromptInput from '../components/PromptInput';
import JsonViewer from '../components/JsonViewer';
import api from '../utils/api';

export default function CreateGPO() {
  const [prompt, setPrompt] = useState('');
  const [result, setResult] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async () => {
    setLoading(true);
    setError('');
    try {
      const { data } = await api.post('/gpo/parse', { prompt });
      setResult(data.gpo);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to generate GPO');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Create GPO from Prompt</h1>
      <PromptInput
        value={prompt}
        onChange={setPrompt}
        onSubmit={handleSubmit}
        loading={loading}
      />
      {error && <p className="text-red-600">{error}</p>}
      {result && (
        <div>
          <h2 className="font-medium">Generated GPO</h2>
          <JsonViewer data={result} />
        </div>
      )}
    </div>
  );
}