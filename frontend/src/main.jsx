
import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import Register from './components/Register/Register.jsx';
import Login from './components/Login/Login.jsx';
import Dashboard from './components/Dashboard/Dashboard.jsx';
import './style.css';

function App() {
  const [page, setPage] = useState('register');
  const [loggedIn, setLoggedIn] = useState(false);
  const [username, setUsername] = useState('');

  const handleLogout = async () => {
    try {
      await fetch('http://127.0.0.1:8000/api/auth/logout/', {
        method: 'POST'
      });
    } catch (error) {
      console.error(error);
    }

    setLoggedIn(false);
    setUsername('');
    setPage('login');
  };

  return (
    <main>
      <header>
        <a href="/">Cars Dealership</a>
        <span>Full-stack Capstone</span>
      </header>

      <nav style={{ textAlign: 'center', margin: '20px' }}>
        {!loggedIn ? (
          <>
            <button onClick={() => setPage('register')}>Create Account</button>
            {' '}
            <button onClick={() => setPage('login')}>Sign In</button>
          </>
        ) : (
          <>
            <span>Welcome, {username} </span>
            <button onClick={handleLogout}>Logout</button>
          </>
        )}
      </nav>

      {!loggedIn && page === 'register' && <Register />}

      {!loggedIn && page === 'login' && (
        <Login onLogin={(name) => {
          setUsername(name);
          setLoggedIn(true);
        }} />
      )}

      {loggedIn && <Dashboard username={username} />}
    </main>
  );
}

createRoot(document.getElementById('root')).render(<App />);
