import { useEffect, useState } from 'react';
import api from '../utils/api';

interface ReportEntry {
  id: number;
  gpo_id: string;
  name: string;
  status: string;
  scope?: string;
}

export default function ReportsPage() {
  const [reports, setReports] = useState<ReportEntry[]>([]);
  const [error, setError] = useState('');

  useEffect(() => {
    async function fetchReports() {
      try {
        const { data } = await api.get('/gpo/reports');
        setReports(data);
      } catch (err: any) {
        setError(err?.response?.data?.detail || 'Failed to fetch reports');
      }
    }
    fetchReports();
  }, []);

  return (
    <div className="space-y-4">
      <h1 className="text-xl font-semibold">GPO Reports</h1>
      {error && <p className="text-red-600">{error}</p>}
      <table className="min-w-full border-collapse border border-slate-300">
        <thead>
          <tr>
            <th className="border border-slate-300 px-2 py-1">ID</th>
            <th className="border border-slate-300 px-2 py-1">GPO ID</th>
            <th className="border border-slate-300 px-2 py-1">Name</th>
            <th className="border border-slate-300 px-2 py-1">Status</th>
            <th className="border border-slate-300 px-2 py-1">Scope</th>
          </tr>
        </thead>
        <tbody>
          {reports.map((r) => (
            <tr key={r.id}>
              <td className="border border-slate-300 px-2 py-1">{r.id}</td>
              <td className="border border-slate-300 px-2 py-1">{r.gpo_id}</td>
              <td className="border border-slate-300 px-2 py-1">{r.name}</td>
              <td className="border border-slate-300 px-2 py-1">{r.status}</td>
              <td className="border border-slate-300 px-2 py-1">{r.scope}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}