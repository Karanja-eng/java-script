import React from 'react';  
import { Edit, Trash2 } from 'lucide-react';  

const DataTable = ({ activeTab, patients, doctors, appointments, handleEdit, handleDelete }) => {  
  const filteredData = () => {  
    if (activeTab === 'patients') {  
      return patients;  
    } else if (activeTab === 'doctors') {  
      return doctors;  
    } else if (activeTab === 'appointments') {  
      return appointments;  
    }  
    return [];  
  };  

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
              
              export default DataTable;  