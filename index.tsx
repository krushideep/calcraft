
import React from 'react';
import ReactDOM from 'react-dom/client';
import posthog from 'posthog-js';
import App from './App';
import CricutStudio from './components/CricutStudio';

// Initialize PostHog
posthog.init('phc_rI5oO1NfNsKq7Hy6IzlCDeFYyIQmS0rIs83MZKBKMeG', {
  api_host: 'https://us.posthog.com',
  loaded: (ph) => {
    if (import.meta.env.DEV) ph.opt_out_capturing();
  }
});

const rootElement = document.getElementById('root');
if (!rootElement) {
  throw new Error("Could not find root element to mount to");
}

// calcrafts.in/#cricut opens the Cricut Studio; everything else is the main designer.
const Root: React.FC = () => {
  const [hash, setHash] = React.useState(window.location.hash);
  React.useEffect(() => {
    const onHash = () => setHash(window.location.hash);
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);
  if (hash === '#cricut') {
    return <CricutStudio onBack={() => { window.location.hash = ''; }} />;
  }
  return <App />;
};

const root = ReactDOM.createRoot(rootElement);
root.render(
  <React.StrictMode>
    <Root />
  </React.StrictMode>
);
