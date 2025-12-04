import React, {useState} from 'react'
import { useNavigate} from 'react-router-dom'
import axios from 'axios'

export default function Signup() {
  const [formData, setFormData] = useState({
    email: '', password: '', name: '', blood_type: '', health_conditions: ''
  });
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSignup = async (e) => {
    e.preventDefault();
    try {
      await axios.post('http://localhost:8000/users', formData);
      navigate('/login');
    } catch (err) {
      setError('Signup failed');
    }
  };

  return (
    <div className="flex justify-center items-center h-screen">
      <div className="bg-white p-8 rounded shadow-md w-96">
        <h2 className="text-2xl mb-4">Sign Up</h2>
        {error && <p className="text-red-500">{error}</p>}
        <div className="space-y-4">
          <input
            type="text"
            placeholder="Name"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <input
            type="email"
            placeholder="Email"
            value={formData.email}
            onChange={(e) => setFormData({ ...formData, email: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <input
            type="password"
            placeholder="Password"
            value={formData.password}
            onChange={(e) => setFormData({ ...formData, password: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <input
            type="text"
            placeholder="Blood Type"
            value={formData.blood_type}
            onChange={(e) => setFormData({ ...formData, blood_type: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <textarea
            placeholder="Health Conditions"
            value={formData.health_conditions}
            onChange={(e) => setFormData({ ...formData, health_conditions: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <button
            onClick={handleSignup}
            className="w-full bg-blue-500 text-white p-2 rounded"
          >
            Sign Up
          </button>
          <a href="/login" className="text-blue-500">Login</a>
        </div>
      </div>
    </div>
  );
}