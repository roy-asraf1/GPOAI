import type { AppProps } from 'next/app';
import { AuthProvider } from '../context/AuthContext';
import { GPOProvider } from '../context/GPOContext';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import Footer from '../components/Footer';
import '../styles/globals.css';

function MyApp({ Component, pageProps }: AppProps) {
  return (
    <AuthProvider>
      <GPOProvider>
        <div className="flex min-h-screen flex-col">
          <Navbar />
          <div className="flex flex-1">
            <Sidebar />
            <main className="flex-1 p-4">
              <Component {...pageProps} />
            </main>
          </div>
          <Footer />
        </div>
      </GPOProvider>
    </AuthProvider>
  );
}

export default MyApp;