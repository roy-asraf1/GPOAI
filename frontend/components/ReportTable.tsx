import { FC } from 'react';
import { Report } from '../types/report';

interface Props {
  reports: Report[];
}

const ReportTable: FC<Props> = ({ reports }) => {
  return (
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
  );
};

export default ReportTable;