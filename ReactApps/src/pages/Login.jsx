import React from 'react';

import { useNavigate } from 'react-router-dom';
export default function Login({ onLogin }) {
  const navigate = useNavigate()
  const handleSubmit = (e) => {
    e.preventDefault();
    onLogin(); // simulate login
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-300">
      <form onSubmit={handleSubmit} className="bg-white p-6 rounded shadow w-80">
        <h2 className="text-2xl font-bold mb-4 text-center">School Admin Login</h2>
        <input type="text" placeholder="Username" className="w-full p-2 border mb-3 rounded" />
        <input type="password" placeholder="Password" className="w-full p-2 border mb-3 rounded" />
        <button className="bg-blue-600 text-white w-full py-2 rounded hover:bg-blue-400" type='submit'
        onClick={() => navigate('/sidebar')}>Login</button>
        <p className='p-2'>Dont have an account... 
            <button  className='bg-blue-600 rounded text-white p-1 hover:bg-blue-400 ' 
              onClick={() => navigate('/signIn')}> Sign In</button>
        </p>
      </form>
    </div>
  );
}
