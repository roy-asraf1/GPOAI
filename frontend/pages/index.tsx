import Link from 'next/link';

export default function Home() {
  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold">Welcome to GPOAI</h1>
      <p>Use the navigation to manage your Group Policy Objects.</p>
      <ul className="list-disc list-inside">
        <li>
          <Link href="/create-gpo" className="text-blue-600 underline">
            Create a new GPO
          </Link>
        </li>
        <li>
          <Link href="/history" className="text-blue-600 underline">
            View audit history
          </Link>
        </li>
        <li>
          <Link href="/merge-gpos" className="text-blue-600 underline">
            Merge GPOs
          </Link>
        </li>
        <li>
          <Link href="/reports" className="text-blue-600 underline">
            Reports
          </Link>
        </li>
      </ul>
    </div>
  );
}