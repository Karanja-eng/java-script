import React, {useState, useEffect} from 'react'
import { useNavigate} from 'react-router-dom'
import axios from 'axios'

export default function UserDashboard() {
  const [patientData, setPatientData] = useState(null);
  const [messages, setMessages] = useState([]);
  const [bookings, setBookings] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchData = async () => {
      try {
        const token = localStorage.getItem('token');
        const [patientRes, msgRes, bookingRes] = await Promise.all([
          axios.get('http://localhost:8000/patients/me', { headers: { Authorization: `Bearer ${token}` } }),
          axios.get('http://localhost:8000/messages', { headers: { Authorization: `Bearer ${token}` } }),
          axios.get('http://localhost:8000/bookings', { headers: { Authorization: `Bearer ${token}` } })
        ]);
        setPatientData(patientRes.data);
        setMessages(msgRes.data);
        setBookings(bookingRes.data);
      } catch (err) {
        navigate('/login');
      }
    };
    fetchData();
  }, [navigate]);

  return (
    <div className="p-8">
      <h1 className="text-3xl mb-4">User Dashboard</h1>
      <a href="/book" className="text-blue-500 mb-4 inline-block">Book Appointment</a>
      {patientData && (
        <div className="mb-8">
          <h2 className="text-2xl">Patient Details</h2>
          <p>Name: {patientData.name}</p>
          <p>Blood Type: {patientData.blood_type}</p>
          <p>Health Conditions: {patientData.health_conditions}</p>
        </div>
      )}
      <div className="mb-8">
        <h2 className="text-2xl">Messages</h2>
        {messages.map((msg) => (
          <p key={msg.id}>{msg.content} - {new Date(msg.created_at).toLocaleString()}</p>
        ))}
      </div>
      <div>
        <h2 className="text-2xl">Bookings</h2>
        {bookings.map((booking) => (
          <p key={booking.id}>{booking.service} on {new Date(booking.date).toLocaleString()}</p>
        ))}
      </div>
    </div>
  );
}