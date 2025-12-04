import React from 'react';  

const Dashboard = ({ patients, doctors, appointments }) => (  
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

export default Dashboard;  