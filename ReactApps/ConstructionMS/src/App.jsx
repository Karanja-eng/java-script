import React, { useState } from 'react';
import { BrowserRouter as Router, Route,Routes  } from 'react-router-dom';
import Portfolio from './Portfolio';
import Booking from './Booking';
import AdminDashboard from './AdminDashboard';
import ClientManagement from './ClientManagement';

// Main App component handling routing
function App() {
  const [isAdmin, ] = useState(true);

  return (
    <Router>
      <div className="min-h-screen bg-gray-100">
        <nav className="bg-blue-600 text-white p-4">
          <div className="container mx-auto flex justify-between">
            <a href="/" className="text-2xl font-bold">Construction Co.</a>
            <div>
              <a href="/" className="mr-4">Portfolio</a>
              <a href="/booking" className="mr-4">Booking</a>
              {isAdmin && <a href="/admin">Admin</a>}
            </div>
          </div>
        </nav>
        <Routes>
          <Route exact path="/" element={< Portfolio />} />
          <Route path="/booking" element={<Booking />} />
          <Route path="/admin" element={<AdminDashboard />} />
          <Route path="/clients" element={<ClientManagement />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;