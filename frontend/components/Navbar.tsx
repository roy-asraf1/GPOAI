import Link from 'next/link';
import { useAuth } from '../hooks/useAuth';

export default function Navbar() {
  const { user, logout } = useAuth();
  return (
    <nav className="flex items-center justify-between bg-gray-800 text-white px-4 py-2">
      <div>
        <Link href="/" className="font-bold text-lg">GPOAI</Link>
      </div>
      <div>
        {user ? (
          <>
            <span className="mr-4">Hello, {user.username}</span>
            <button onClick={logout} className="underline">Logout</button>
          </>
        ) : (
          <Link href="/login" className="underline">Login</Link>
        )}
      </div>
    </nav>
  );
}