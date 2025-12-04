import React, { useState, useEffect } from 'react';
import DocumentGenerator from './DocumentGenerator';
import axios from 'axios'
import { Link } from 'react-router-dom';
import  { ArrowLeftSquare} from 'lucide-react'
// Client management component for admin

const API_BASE_URL = 'http://localhost:5000/api'

function ClientManagement() {
  const [clients, setClients] = useState([]);
  const [selectedClient, setSelectedClient] = useState(null);
  const [newClient, setNewClient] = useState({ name: '', address: '', projectName: '', projectType: '' });

  const fetchClients = async () => {
    try{
    console.log('Fetching Clients from :', `${API_BASE_URL}/clients`);
    const response = await axios.get(`${API_BASE_URL}/clients`);
    console.log('Fetched clients:', response.data)
    setClients(response.data)
  }catch (err) {
      console.error('Error fetching clients:', err.response ? err.response.data : err.message)
  }
  
  }
  
  useEffect(() => {
    fetchClients()
  }, []);

  const handleAddClient = async () => {
    console.log('Sending POst to:', `${API_BASE_URL}/clients`, 'with data:', newClient)
    try {
      const response = await axios.post(`${API_BASE_URL}/clients`, newClient) 
      console.log('New Client Added:', response.data)
      await fetchClients()
      setNewClient({ name: '', address: '', projectName: '', projectType: ''})
    }catch (err) {
      console.error('Error adding clinet:', err.response ? err.response.data : err.message)
    }
   
  };

  const handleSelectClient = async (clientId) => {
    try {
      console.log('Fetching client:', `${API_BASE_URL}/clients/${clientId}`)
      const response = await axios.get(`${API_BASE_URL}/clients/${clientId}`)
      setSelectedClient(response.data)
    } catch (err) {
      console.error('Error fetching client:', err.response ? err.response.data : err.message);
    }
  };

  return (
    <div className="container mx-auto p-4 ">
      
        <Link  className='' to='/admin'><ArrowLeftSquare 
        style={{size: 20}}/></Link>
      
      <h1 className="text-3xl font-bold mb-4 text-black">Client Management</h1>
      <div className="mb-4">
        <h2 className="text-2xl font-semibold mb-2">Add New Client</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <input
            type="text"
            placeholder="Name"
            value={newClient.name}
            onChange={(e) => setNewClient({ ...newClient, name: e.target.value })}
            className="border rounded p-2"
          />
          <input
            type="text"
            placeholder="Address"
            value={newClient.address}
            onChange={(e) => setNewClient({ ...newClient, address: e.target.value })}
            className="border rounded p-2"
          />
          <input
            type="text"
            placeholder="Project Name"
            value={newClient.projectName}
            onChange={(e) => setNewClient({ ...newClient, projectName: e.target.value })}
            className="border rounded p-2"
          />
          <input
            type="text"
            placeholder="Project Type"
            value={newClient.projectType}
            onChange={(e) => setNewClient({ ...newClient, projectType: e.target.value })}
            className="border rounded p-2"
          />
          <button
            onClick={handleAddClient}
            className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          >
            Add Client
          </button>
        </div>
      </div>
      <h2 className="text-2xl font-semibold mb-2">Clients</h2>
      <table className="w-full border-collapse border">
        <thead>
          <tr className="bg-gray-200">
            <th className="border p-2">Name</th>
            <th className="border p-2">Project Name</th>
            <th className="border p-2">Actions</th>
          </tr>
        </thead>
        <tbody>
          {clients.map(client => (
            <tr key={client.id}>
              <td className="border p-2">{client.name}</td>
              <td className="border p-2">{client.projectName}</td>
              <td className="border p-2">
                <button
                  onClick={() => handleSelectClient(client.id)}
                  className="bg-blue-600 text-white px-2 py-1 rounded"
                >
                  View Details
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      {selectedClient && (
        <div className="mt-4">
          <h2 className="text-2xl font-semibold mb-2">Client Details</h2>
          <p><strong>Name:</strong> {selectedClient.name}</p>
          <p><strong>Address:</strong> {selectedClient.address}</p>
          <p><strong>Project Name:</strong> {selectedClient.projectName}</p>
          <p><strong>Project Type:</strong> {selectedClient.projectType}</p>
          <DocumentGenerator clientId={selectedClient.id} />
        </div>
      )}
    </div>
  );
}

export default ClientManagement;