import React,  { useState, useEffect } from 'react'
import axios from 'axios'

export default function BookingManagement() {

  const [bookings, setBookings] = useState([]);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchBookings = async () => {
      try {
        const token = localStorage.getItem('token');
        const response = await axios.get('http://localhost:8000/bookings', {
          headers: { Authorization: `Bearer ${token}` }
        });
        setBookings(response.data);
      } catch (err) {
        setError('Failed to fetch bookings');
      }
    };
    fetchBookings();
  }, []);

  const handleConfirm = async (id) => {
    try {
      const token = localStorage.getItem('token');
      await axios.put(`http://localhost:8000/bookings/${id}/confirm`, {}, {
        headers: { Authorization: `Bearer ${token}` }
      });
      const response = await axios.get('http://localhost:8000/bookings', {
        headers: { Authorization: `Bearer ${token}` }
      });
      setBookings(response.data);
    } catch (err) {
      setError('Confirmation failed');
    }
  };

  return (
    <div className="p-8">
      <h1 className="text-3xl mb-4">Booking Management</h1>
      {error && <p className="text-red-500">{error}</p>}
      <div>
        <h2 className="text-2xl mb-4">Bookings</h2>
        {bookings.map((booking) => (
          <div key={booking.id} className="flex justify-between items-center mb-2">
            <span>{booking.service} - {new Date(booking.date).toLocaleString()} - {booking.status}</span>
            {booking.status === 'pending' && (
              <button
                onClick={() => handleConfirm(booking.id)}
                className="bg-green-500 text-white p-1 rounded"
              >
                Confirm
              </button>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}