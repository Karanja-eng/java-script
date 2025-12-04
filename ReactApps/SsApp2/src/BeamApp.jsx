

import React, { useState, useEffect } from 'react';
import { Search  , Plus, Edit, Trash2, ChevronLeft, ChevronRight } from 'lucide-react';
 import axios  from 'axios'

const HospitalManagementSystem = () => {
  // State management
  const [activeTab, setActiveTab] = useState('dashboard');
  const [patients, setPatients] = useState([]);
  const [doctors, setDoctors] = useState([]);
  const [appointments, setAppointments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [showAddForm, setShowAddForm] = useState(false);
  const [formData, setFormData] = useState({});
  const [editingId, setEditingId] = useState(null);
  

  // Simulating API calls (would connect to Python backend)

  useEffect(() => {
    axios.get('http://127.0.0.1:5000/patients')
    .then(response => {
      setPatients(response.data)
      setLoading(false)
    })
    .catch(error => {
      console.error('Error fetching patients', error)
      setLoading(false)
    })

  }, [])
  useEffect(() => {
    // In a real application, these would be fetch calls to your Python API
    //setPatients([
      //{ id: 1, name: 'John Doe', age: 45, gender: 'Male', contact: '123-456-7890', condition: 'Hypertension' },
      //{ id: 2, name: 'Jane Smith', age: 32, gender: 'Female', contact: '098-765-4321', condition: 'Diabetes' },
      //{ id: 3, name: 'Robert Johnson', age: 67, gender: 'Male', contact: '555-123-4567', condition: 'Arthritis' }
    //]);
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

  // Handle form input changes
  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });
  };

  // Add or update record
  const handleSubmit = (e) => {
    e.preventDefault();
    
    // This would be a POST or PUT request to your Python backend
    if (activeTab === 'patients') {
      if (editingId) {
        setPatients(patients.map(p => p.id === editingId ? { ...formData, id: editingId } : p));
      } else {
        setPatients([...patients, { ...formData, id: patients.length + 1 }]);
      }
    } else if (activeTab === 'doctors') {
      if (editingId) {
        setDoctors(doctors.map(d => d.id === editingId ? { ...formData, id: editingId } : d));
      } else {
        setDoctors([...doctors, { ...formData, id: doctors.length + 1 }]);
      }
    } else if (activeTab === 'appointments') {
      if (editingId) {
        setAppointments(appointments.map(a => a.id === editingId ? { ...formData, id: editingId } : a));
      } else {
        setAppointments([...appointments, { ...formData, id: appointments.length + 1 }]);
      }
    }
    
    // Reset form
    setFormData({});
    setShowAddForm(false);
    setEditingId(null);
  };

  // Edit record
  const handleEdit = (item) => {
    setFormData(item);
    setEditingId(item.id);
    setShowAddForm(true);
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

  // Rendering tabs
  const renderTabs = () => (
    <div className="flex border-b border-gray-200 mb-4">
      {['dashboard', 'patients', 'doctors', 'appointments'].map(tab => (
        <button
          key={tab}
          onClick={() => setActiveTab(tab)}
          className={`px-4 py-2 ${activeTab === tab 
            ? 'text-blue-600 border-b-2 border-blue-600 font-medium' 
            : 'text-gray-500 hover:text-gray-700'}`}
        >
          {tab.charAt(0).toUpperCase() + tab.slice(1)}
        </button>
      ))}
    </div>
  );

  // Rendering forms
  const renderForm = () => {
    if (!showAddForm) return null;

    let formFields = [];
    if (activeTab === 'patients') {
      formFields = [
        { name: 'name', label: 'Full Name', type: 'text' },
        { name: 'age', label: 'Age', type: 'number' },
        { name: 'gender', label: 'Gender', type: 'select', options: ['Male', 'Female', 'Other'] },
        { name: 'contact', label: 'Contact Number', type: 'text' },
        { name: 'condition', label: 'Medical Condition', type: 'text' }
      ];
    } else if (activeTab === 'doctors') {
      formFields = [
        { name: 'name', label: 'Full Name', type: 'text' },
        { name: 'specialization', label: 'Specialization', type: 'text' },
        { name: 'contact', label: 'Contact Number', type: 'text' }
      ];
    } else if (activeTab === 'appointments') {
      formFields = [
        { name: 'patientId', label: 'Patient', type: 'select', options: patients.map(p => ({ value: p.id, label: p.name })) },
        { name: 'doctorId', label: 'Doctor', type: 'select', options: doctors.map(d => ({ value: d.id, label: d.name })) },
        { name: 'date', label: 'Date', type: 'date' },
        { name: 'time', label: 'Time', type: 'time' },
        { name: 'status', label: 'Status', type: 'select', options: ['Scheduled', 'Confirmed', 'Completed', 'Cancelled'] }
      ];
    }

    return (
      <div className="mb-6 p-4 bg-gray-50 rounded-lg">
        <h3 className="text-lg font-medium mb-4">{editingId ? 'Edit' : 'Add'} {activeTab.slice(0, -1)}</h3>
        <form onSubmit={handleSubmit}>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {formFields.map(field => (
              <div key={field.name} className="mb-3">
                <label className="block text-sm font-medium text-gray-700">{field.label}</label>
                {field.type === 'select' ? (
                  <select
                    name={field.name}
                    value={formData[field.name] || ''}
                    onChange={handleInputChange}
                    className="mt-1 block w-full py-2 px-3 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                    required
                  >
                    <option value="">Select {field.label}</option>
                    {Array.isArray(field.options) && field.options.map(option => (
                      typeof option === 'object' ? (
                        <option key={option.value} value={option.value}>{option.label}</option>
                      ) : (
                        <option key={option} value={option}>{option}</option>
                      )
                    ))}
                  </select>
                ) : (
                  <input
                    type={field.type}
                    name={field.name}
                    value={formData[field.name] || ''}
                    onChange={handleInputChange}
                    className="mt-1 block w-full py-2 px-3 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                    required
                  />
                )}
              </div>
            ))}
          </div>
          <div className="flex justify-end mt-4">
            <button
              type="button"
              onClick={() => {
                setShowAddForm(false);
                setEditingId(null);
                setFormData({});
              }}
              className="mr-2 px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
            >
              Cancel
            </button>
            <button
              type="submit"
              className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700"
            >
              {editingId ? 'Update' : 'Save'}
            </button>
          </div>
        </form>
      </div>
    );
  };

  // Rendering dashboard
  const renderDashboard = () => (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div className="bg-blue-50 p-6 rounded-lg shadow">
        <h3 className="text-xl font-medium text-blue-600 mb-2">Patients</h3>
        <p className="text-3xl font-bold">{patients.length}</p>
        <p className="text-gray-500">Registered patients</p>
      </div>
      <div className="bg-green-50 p-6 rounded-lg shadow">
        <h3 className="text-xl font-medium text-green-600 mb-2">Doctors</h3>
        <p className="text-3xl font-bold">{doctors.length}</p>
        <p className="text-gray-500">Staff physicians</p>
      </div>
      <div className="bg-purple-50 p-6 rounded-lg shadow">
        <h3 className="text-xl font-medium text-purple-600 mb-2">Appointments</h3>
        <p className="text-3xl font-bold">{appointments.length}</p>
        <p className="text-gray-500">Scheduled today</p>
      </div>
      <div className="md:col-span-3 bg-white p-6 rounded-lg shadow">
        <h3 className="text-xl font-medium mb-4">Recent Appointments</h3>
        <table className="min-w-full">
          <thead>
            <tr>
              <th className="px-4 py-2 text-left text-sm font-medium text-gray-500">Patient</th>
              <th className="px-4 py-2 text-left text-sm font-medium text-gray-500">Doctor</th>
              <th className="px-4 py-2 text-left text-sm font-medium text-gray-500">Date & Time</th>
              <th className="px-4 py-2 text-left text-sm font-medium text-gray-500">Status</th>
            </tr>
          </thead>
          <tbody>
            {appointments.slice(0, 3).map(appointment => {
              const patient = patients.find(p => p.id === appointment.patientId);
              const doctor = doctors.find(d => d.id === appointment.doctorId);
              
              return (
                <tr key={appointment.id}>
                  <td className="px-4 py-2">{patient ? patient.name : 'Unknown'}</td>
                  <td className="px-4 py-2">{doctor ? doctor.name : 'Unknown'}</td>
                  <td className="px-4 py-2">{appointment.date} at {appointment.time}</td>
                  <td className="px-4 py-2">
                    <span className={`inline-flex px-2 py-1 text-xs rounded-full ${
                      appointment.status === 'Completed' ? 'bg-green-100 text-green-800' :
                      appointment.status === 'Cancelled' ? 'bg-red-100 text-red-800' :
                      appointment.status === 'Confirmed' ? 'bg-blue-100 text-blue-800' :
                      'bg-yellow-100 text-yellow-800'
                    }`}>
                      {appointment.status}
                    </span>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );

  // Rendering data tables
  const renderDataTable = () => {
    const data = filteredData();
    
    if (activeTab === 'patients') {
      return (
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Age</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Gender</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Contact</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Condition</th>
              <th className="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {data.map(patient => (
              <tr key={patient.id}>
                <td className="px-6 py-4 whitespace-nowrap">{patient.name}</td>
                <td className="px-6 py-4 whitespace-nowrap">{patient.age}</td>
                <td className="px-6 py-4 whitespace-nowrap">{patient.gender}</td>
                <td className="px-6 py-4 whitespace-nowrap">{patient.contact}</td>
                <td className="px-6 py-4 whitespace-nowrap">{patient.condition}</td>
                <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                  <button onClick={() => handleEdit(patient)} className="text-blue-600 hover:text-blue-900 mr-3">
                    <Edit size={18} />
                  </button>
                  <button onClick={() => handleDelete(patient.id)} className="text-red-600 hover:text-red-900">
                    <Trash2 size={18} />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      );
    } else if (activeTab === 'doctors') {
      return (
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Specialization</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Contact</th>
              <th className="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {data.map(doctor => (
              <tr key={doctor.id}>
                <td className="px-6 py-4 whitespace-nowrap">{doctor.name}</td>
                <td className="px-6 py-4 whitespace-nowrap">{doctor.specialization}</td>
                <td className="px-6 py-4 whitespace-nowrap">{doctor.contact}</td>
                <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                  <button onClick={() => handleEdit(doctor)} className="text-blue-600 hover:text-blue-900 mr-3">
                    <Edit size={18} />
                  </button>
                  <button onClick={() => handleDelete(doctor.id)} className="text-red-600 hover:text-red-900">
                    <Trash2 size={18} />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      );
    } else if (activeTab === 'appointments') {
      return (
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Patient</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Doctor</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Time</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
              <th className="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {data.map(appointment => {
              const patient = patients.find(p => p.id === appointment.patientId);
              const doctor = doctors.find(d => d.id === appointment.doctorId);
              
              return (
                <tr key={appointment.id}>
                  <td className="px-6 py-4 whitespace-nowrap">{patient ? patient.name : 'Unknown'}</td>
                  <td className="px-6 py-4 whitespace-nowrap">{doctor ? doctor.name : 'Unknown'}</td>
                  <td className="px-6 py-4 whitespace-nowrap">{appointment.date}</td>
                  <td className="px-6 py-4 whitespace-nowrap">{appointment.time}</td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className={`inline-flex px-2 py-1 text-xs rounded-full ${
                      appointment.status === 'Completed' ? 'bg-green-100 text-green-800' :
                      appointment.status === 'Cancelled' ? 'bg-red-100 text-red-800' :
                      appointment.status === 'Confirmed' ? 'bg-blue-100 text-blue-800' :
                      'bg-yellow-100 text-yellow-800'
                    }`}>
                      {appointment.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                    <button onClick={() => handleEdit(appointment)} className="text-blue-600 hover:text-blue-900 mr-3">
                      <Edit size={18} />
                    </button>
                    <button onClick={() => handleDelete(appointment.id)} className="text-red-600 hover:text-red-900">
                      <Trash2 size={18} />
                    </button>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      );
    }
    
    return null;
  };

  // Render search and add controls
  const renderControls = () => {
    if (activeTab === 'dashboard') return null;
    
    return (
      <div className="flex justify-between mb-4">
        <div className="relative">
          <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
            <Search size={18} className="text-gray-400" />
          </div>
          <input
            type="text"
            className="focus:ring-blue-500 focus:border-blue-500 block w-full pl-10 pr-3 py-2 border border-gray-300 rounded-md"
            placeholder={`Search ${activeTab}...`}
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        <button
          onClick={() => setShowAddForm(!showAddForm)}
          className="px-4 py-2 bg-blue-600 text-white rounded-md inline-flex items-center hover:bg-blue-700"
        >
          <Plus size={18} className="mr-1" /> 
          Add {activeTab.slice(0, -1)}
        </button>
      </div>
    );
  };

  // Pagination component
  const renderPagination = () => {
    if (activeTab === 'dashboard') return null;
    
    return (
      <div className="flex items-center justify-between border-t border-gray-200 bg-white px-4 py-3 sm:px-6 mt-4">
        <div className="flex flex-1 justify-between sm:hidden">
          <button className="relative inline-flex items-center rounded-md border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50">
            <ChevronLeft size={16} className="mr-1" /> Previous
          </button>
          <button className="relative ml-3 inline-flex items-center rounded-md border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50">
            Next <ChevronRight size={16} className="ml-1" />
          </button>
        </div>
        <div className="hidden sm:flex sm:flex-1 sm:items-center sm:justify-between">
          <div>
            <p className="text-sm text-gray-700">
              Showing <span className="font-medium">1</span> to <span className="font-medium">{filteredData().length}</span> of{" "}
              <span className="font-medium">{filteredData().length}</span> results
            </p>
          </div>
          <div>
            <nav className="isolate inline-flex -space-x-px rounded-md shadow-sm" aria-label="Pagination">
              <button className="relative inline-flex items-center rounded-l-md px-2 py-2 text-gray-400 ring-1 ring-inset ring-gray-300 hover:bg-gray-50 focus:z-20 focus:outline-offset-0">
                <ChevronLeft size={16} />
              </button>
              <button className="relative inline-flex items-center px-4 py-2 text-sm font-semibold text-white bg-blue-600 focus:z-20">
                1
              </button>
              <button className="relative inline-flex items-center rounded-r-md px-2 py-2 text-gray-400 ring-1 ring-inset ring-gray-300 hover:bg-gray-50 focus:z-20 focus:outline-offset-0">
                <ChevronRight size={16} />
              </button>
            </nav>
          </div>
        </div>
      </div>
    );
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-xl font-medium text-gray-500">Loading...</div>
      </div>
    );
  }

  return (
    <div className="container  mx-auto px-4 py-6">
      <header className="bg-white shadow-sm rounded-lg mb-6 p-4">
        <h1 className="text-2xl font-bold text-gray-800">Hospital Management System</h1>
      </header>
      
      <main className="bg-white shadow-sm rounded-lg p-6">
        {renderTabs()}
        
        {activeTab === 'dashboard' ? (
          renderDashboard()
        ) : (
          <>
            {renderControls()}
            {renderForm()}
            <div className="overflow-x-auto">
              {renderDataTable()}
            </div>
            {renderPagination()}
          </>
        )}
      </main>
    </div>
  );
};

export default HospitalManagementSystem;