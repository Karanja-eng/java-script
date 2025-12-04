import React, { useState} from  'react'
import axios from 'axios'
export default function MessageManagement() {
  const [formData, setFormData] = useState({ user_id: '', content: '' });
  const [error, setError] = useState('');

  const handleSend = async (e) => {
    e.preventDefault();
    try {
      const token = localStorage.getItem('token');
      await axios.post('http://localhost:8000/messages', formData, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setFormData({ user_id: '', content: '' });
    } catch (err) {
      setError('Failed to send message');
    }
  };

  return (
    <div className="p-8">
      <h1 className="text-3xl mb-4">Message Management</h1>
      {error && <p className="text-red-500">{error}</p>}
      <div>
        <h2 className="text-2xl mb-4">Send Message</h2>
        <div className="space-y-4">
          <input
            type="text"
            placeholder="User ID"
            value={formData.user_id}
            onChange={(e) => setFormData({ ...formData, user_id: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <textarea
            placeholder="Message Content"
            value={formData.content}
            onChange={(e) => setFormData({ ...formData, content: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <button
            onClick={handleSend}
            className="w-full bg-blue-500 text-white p-2 rounded"
          >
            Send Message
          </button>
        </div>
      </div>
    </div>
  );
}