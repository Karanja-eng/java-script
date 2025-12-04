import React, {useState} from 'react'
import { useNavigate} from 'react-router-dom'
import axios from 'axios'


export default function BookAppointment() {
  const [formData, setFormData] = useState({ service: '', date: '', payment_status: 'pending' });
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleBooking = async (e) => {
    e.preventDefault();
    try {
      const token = localStorage.getItem('token');
      const bookingRes = await axios.post('http://localhost:8000/bookings', formData, {
        headers: { Authorization: `Bearer ${token}` }
      });
      // Mock payment authentication
      await axios.post('http://localhost:8000/payments', {
        booking_id: bookingRes.data.id,
        amount: 100,
        status: 'completed'
      }, { headers: { Authorization: `Bearer ${token}` } });
      navigate('/user');
    } catch (err) {
      setError('Booking failed');
    }
  };

  return (
    <div className="flex justify-center flex-col items-center h-screen">
      <button onClick={() => navigate('/landing')} className='bg-pink-400 rounded  hover:bg-pink-800 p-3'>Back</button>
      <div className="bg-white p-8 rounded shadow-md w-96">
        <h2 className="text-2xl mb-4">Book Appointment</h2>
        {error && <p className="text-red-500">{error}</p>}
        <div className="space-y-4">
          <input
            type="text"
            placeholder="Service (e.g., Maternity Checkup)"
            value={formData.service}
            onChange={(e) => setFormData({ ...formData, service: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <input
            type="datetime-local"
            value={formData.date}
            onChange={(e) => setFormData({ ...formData, date: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <button
            onClick={handleBooking}
            className="w-full bg-blue-500 text-white p-2 rounded"
          >
            Book and Pay
          </button>
        </div>
      </div>
    </div>
  );
}