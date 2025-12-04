import React, {useState, useEffect} from 'react'
import axios from 'axios'

export default function PatientManagement() {
  const [patients, setPatients] = useState([]);
  const [formData, setFormData] = useState({ id: null, name: '', blood_type: '', health_conditions: '' });
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchPatients = async () => {
      try {
        const token = localStorage.getItem('token');
        const response = await axios.get('http://localhost:8000/patients', {
          headers: { Authorization: `Bearer ${token}` }
        });
        setPatients(response.data);
      } catch (err) {
        setError('Failed to fetch patients');
      }
    };
    fetchPatients();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const token = localStorage.getItem('token');
      if (formData.id) {
        await axios.put(`http://localhost:8000/patients/${formData.id}`, formData, {
          headers: { Authorization: `Bearer ${token}` }
        });
      } else {
        await axios.post('http://localhost:8000/patients', formData, {
          headers: { Authorization: `Bearer ${token}` }
        });
      }
      setFormData({ id: null, name: '', blood_type: '', health_conditions: '' });
      const response = await axios.get('http://localhost:8000/patients', {
        headers: { Authorization: `Bearer ${token}` }
      });
      setPatients(response.data);
    } catch (err) {
      setError('Operation failed');
    }
  };

  const handleEdit = (patient) => {
    setFormData(patient);
  };

  const handleDelete = async (id) => {
    try {
      const token = localStorage.getItem('token');
      await axios.delete(`http://localhost:8000/patients/${id}`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setPatients(patients.filter((p) => p.id !== id));
    } catch (err) {
      setError('Delete failed');
    }
  };

  return (
    <div className="p-8">
      <h1 className="text-3xl mb-4">Patient Management</h1>
      {error && <p className="text-red-500">{error}</p>}
      <div className="mb-8">
        <h2 className="text-2xl mb-4">Add/Edit Patient</h2>
        <div className="space-y-4">
          <input
            type="text"
            placeholder="Name"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <input
            type="text"
            placeholder="Blood Type"
            value={formData.blood_type}
            onChange={(e) => setFormData({ ...formData, blood_type: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <textarea
            placeholder="Health Conditions"
            value={formData.health_conditions}
            onChange={(e) => setFormData({ ...formData, health_conditions: e.target.value })}
            className="w-full p-2 border rounded"
          />
          <button
            onClick={handleSubmit}
            className="w-full bg-blue-500 text-white p-2 rounded"
          >
            {formData.id ? 'Update' : 'Add'} Patient
          </button>
        </div>
      </div>
      <div>
        <h2 className="text-2xl mb-4">Patients</h2>
        {patients.map((patient) => (
          <div key={patient.id} className="flex justify-between items-center mb-2">
            <span>{patient.name} - {patient.blood_type}</span>
            <div>
              <button
                onClick={() => handleEdit(patient)}
                className="bg-yellow-500 text-white p-1 rounded mr-2"
              >
                Edit
              </button>
              <button
                onClick={() => handleDelete(patient.id)}
                className="bg-red-500 text-white p-1 rounded"
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}