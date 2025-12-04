 export default function AdminDashboard() {
  return (
    <div className="p-8">
      <h1 className="text-3xl mb-4">Admin Dashboard</h1>
      <div className="space-y-4">
        <a href="/admin/patients" className="block text-blue-500">Manage Patients</a>
        <a href="/admin/bookings" className="block text-blue-500">Manage Bookings</a>
        <a href="/admin/messages" className="block text-blue-500">Send Messages</a>
        <a href="/admin/payments" className="block text-blue-500">Payment Status</a>
      </div>
    </div>
  );
}