import  {BrowserRouter as  Router, Routes, Route } from 'react-router-dom'

import Login from './Login'
import Signup from './Signup'
import UserDashboard from './UserDashboard'
import BookAppointment from './BookAppointment'
import AdminDashboard from './AdminDashboard'
import PatientManagement from './PatientManagement'
import BookingManagement from './BookingManagement'
import MessageManagement from './MessageManagement'
import PaymentStatus from './PaymentStatus'
import LandingPage  from './Landingpage'




 export default function App() {
  return (
    <Router>
     
      <Routes>
        <Route exact path="/" element={<LandingPage />} />
        <Route path="/landing" element={<LandingPage />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/user" element={<UserDashboard />} />
        <Route path="/book" element={<BookAppointment />} />
        <Route path="/admin" element={<AdminDashboard />} />
        <Route path="/admin/patients" element={<PatientManagement />} />
        <Route path="/admin/bookings" element={<BookingManagement />} />
        <Route path="/admin/messages" element={<MessageManagement />} />
        <Route path="/admin/payments" element={<PaymentStatus />} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </Router>
  );
}

