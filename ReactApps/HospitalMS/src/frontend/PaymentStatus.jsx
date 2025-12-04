import React,  { useState, useEffect } from 'react'
import axios from 'axios'

 export default function PaymentStatus() {
  const [payments, setPayments] = useState([]);
  const [stats, setStats] = useState({ total_patients: 0, unpaid_bills: 0 });
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const token = localStorage.getItem('token');
        const [paymentRes, statsRes] = await Promise.all([
          axios.get('http://localhost:8000/payments', { headers: { Authorization: `Bearer ${token}` } }),
          axios.get('http://localhost:8000/admin/stats', { headers: { Authorization: `Bearer ${token}` } })
        ]);
        setPayments(paymentRes.data);
        setStats(statsRes.data);
      } catch (err) {
        setError('Failed to fetch data');
      }
    };
    fetchData();
  }, []);

  return (
    <div className="p-8">
      <h1 className="text-3xl mb-4">Payment Status</h1>
      {error && <p className="text-red-500">{error}</p>}
      <div className="mb-8">
        <h2 className="text-2xl mb-4">Statistics</h2>
        <p>Total Patients: {stats.total_patients}</p>
        <p>Patients with Unpaid Bills: {stats.unpaid_bills}</p>
      </div>
      <div>
        <h2 className="text-2xl mb-4">Payments</h2>
        {payments.map((payment) => (
          <p key={payment.id}>
            Booking ID: {payment.booking_id} - Amount: {payment.amount} - Status: {payment.status}
          </p>
        ))}
      </div>
    </div>
  );
}