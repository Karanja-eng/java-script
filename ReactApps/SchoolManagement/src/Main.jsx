import React, { useState, useEffect } from 'react';  
import Tabs from './pages/Tabs';  
import Form from './pages/Forms';  
import Dashboard from './pages/Dashboard';  
import DataTable from './pages/Datatable';  
import Controls from './pages/Controls';  
import Pagination from './pages/Pagination';  


const HospitalManagementSystem = () => {  
  const [activeTab, setActiveTab] = useState('dashboard');  
  const [patients, setPatients] = useState([]);  
  const [doctors, setDoctors] = useState([]);  
  const [appointments, setAppointments] = useState([]);  
  const [loading, setLoading] = useState(true);  
  const [searchTerm, setSearchTerm] = useState('');  
  const [showAddForm, setShowAddForm] = useState(false);  
  const [formData, setFormData] = useState({});  
  const [editingId, setEditingId] = useState(null);  


  const handleEdit = (item) => {
    setFormData(item);
    setEditingId(item.id);
    setShowAddForm(true);
  };
  // Filter data based on search
  const filteredData = () => {
    if (activeTab === 'patients') {
      return patients.filter(p => 
        p.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        p.condition.toLowerCase().includes(searchTerm.toLowerCase())
      );
    } else if (activeTab === 'doctors') {
      return doctors.filter(d => 
        d.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        d.specialization.toLowerCase().includes(searchTerm.toLowerCase())
      );
    } else if (activeTab === 'appointments') {
      return appointments.filter(a => 
        a.date.includes(searchTerm) ||
        a.status.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }
    return [];
  };
  // Delete record
  const handleDelete = (id) => {
    // This would be a DELETE request to your Python backend
    if (activeTab === 'patients') {
      setPatients(patients.filter(p => p.id !== id));
    } else if (activeTab === 'doctors') {
      setDoctors(doctors.filter(d => d.id !== id));
    } else if (activeTab === 'appointments') {
      setAppointments(appointments.filter(a => a.id !== id));
    }
  };



  useEffect(() => {  
    // Simulated API call to fetch data  
    setPatients([  
      // Sample data  
      { id: 1, name: 'John Doe', age: 45, gender: 'Male', contact: '123-456-7890', condition: 'Hypertension' },  
      { id: 2, name: 'Jane Smith', age: 32, gender: 'Female', contact: '098-765-4321', condition: 'Diabetes' },  
      { id: 3, name: 'Robert Johnson', age: 67, gender: 'Male', contact: '555-123-4567', condition: 'Arthritis' }  
    ]);  
    setDoctors([  
      { id: 1, name: 'Dr. Emily Clark', specialization: 'Cardiology', contact: '555-111-2222' },  
      { id: 2, name: 'Dr. Michael Chen', specialization: 'Neurology', contact: '555-333-4444' }  
    ]);  
    setAppointments([  
      { id: 1, patientId: 1, doctorId: 1, date: '2025-04-18', time: '10:00 AM', status: 'Scheduled' },  
      { id: 2, patientId: 2, doctorId: 2, date: '2025-04-19', time: '2:30 PM', status: 'Confirmed' }  
    ]);  
    setLoading(false);  
  }, []);  

  // Other state management and helper functions...  

  if (loading) {  
    return (  
      <div className="flex items-center justify-center h-screen">  
        <div className="text-xl font-medium text-gray-500">Loading...</div>  
      </div>  
    );  
  }  

  return (  
    <div className="container mx-auto px-4 py-6">  
      <header className="bg-white shadow-sm rounded-lg mb-6 p-4">  
        <h1 className="text-2xl font-bold text-gray-800">Hospital Management System</h1>  
      </header>  
      
      <main className="bg-white shadow-sm rounded-lg p-6">  
        <Tabs activeTab={activeTab} setActiveTab={setActiveTab} />  
        
        {activeTab === 'dashboard' ? (  
          <Dashboard patients={patients} doctors={doctors} appointments={appointments} />  
        ) : (  
          <>  
            <Controls activeTab={activeTab} searchTerm={searchTerm} setSearchTerm={setSearchTerm} setShowAddForm={setShowAddForm} />  
            {showAddForm && 
                <Form activeTab={activeTab} formData={formData} setFormData={setFormData} 
                        patients={patients} doctors={doctors} appointments={appointments}
                        setPatients={setPatients} setDoctors={setDoctors} setAppointments={setAppointments}
                        editingId ={editingId} setEditingId={setEditingId} setShowAddForm={setShowAddForm} />}  
            <div className="overflow-x-auto">  
              <DataTable activeTab={activeTab} patients={patients} doctors={doctors} appointments={appointments} handleEdit={handleEdit} handleDelete={handleDelete} />  
            </div>  
            <Pagination activeTab={activeTab} filteredData={filteredData} />  
          </>  
        )}  
      </main>  
    </div>  
  );  
};  

export default HospitalManagementSystem;  