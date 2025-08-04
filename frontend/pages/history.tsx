import { useEffect, useState } from 'react';
import api from '../utils/api';

interface HistoryRecord {
  id: string;
  user: string;
  action: string;
  gpo_id?: string;
  timestamp: string;
}

export default function HistoryPage() {
  const [records, setRecords] = useState<HistoryRecord[]>([]);
  const [error, setError] = useState('');

  useEffect(() => {
    async function fetchHistory() {
      try {
        const { data } = await api.get('/gpo/history');
        setRecords(data);
      } catch (err: any) {
        setError(err?.response?.data?.detail || 'Failed to fetch history');
      }
    }
    fetchHistory();
  }, []);

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">Audit History</h1>
      {error && <p className="text-red-600">{error}</p>}
      <table className="min-w-full border-collapse border border-slate-300">
        <thead>
          <tr>
            <th className="border border-slate-300 px-2 py-1">ID</th>
            <th className="border border-slate-300 px-2 py-1">User</th>
            <th className="border border-slate-300 px-2 py-1">Action</th>
            <th className="border border-slate-300 px-2 py-1">GPO ID</th>
            <th className="border border-slate-300 px-2 py-1">Timestamp</th>
          </tr>
        </thead>
        <tbody>
          {records.map((r) => (
            <tr key={r.id}>
              <td className="border border-slate-300 px-2 py-1">{r.id}</td>
              <td className="border border-slate-300 px-2 py-1">{r.user}</td>
              <td className="border border-slate-300 px-2 py-1">{r.action}</td>
              <td className="border border-slate-300 px-2 py-1">{r.gpo_id}</td>
              <td className="border border-slate-300 px-2 py-1">{r.timestamp}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}