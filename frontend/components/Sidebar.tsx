import Link from 'next/link';

export default function Sidebar() {
  return (
    <aside className="w-64 bg-gray-100 border-r p-4 hidden md:block">
      <nav className="space-y-2">
        <Link href="/" className="block hover:text-blue-600">Home</Link>
        <Link href="/create-gpo" className="block hover:text-blue-600">Create GPO</Link>
        <Link href="/history" className="block hover:text-blue-600">History</Link>
        <Link href="/merge-gpos" className="block hover:text-blue-600">Merge GPOs</Link>
        <Link href="/reports" className="block hover:text-blue-600">Reports</Link>
        <Link href="/settings" className="block hover:text-blue-600">Settings</Link>
      </nav>
    </aside>
  );
}