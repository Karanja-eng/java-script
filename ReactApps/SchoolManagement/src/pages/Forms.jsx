import React from 'react';  

const Form = ({ activeTab, formData, setFormData, editingId, setAppointments, setDoctors, patients,doctors, appointments,  setPatients, setEditingId, setShowAddForm }) => {  
  const handleChange = (e) => {  
    const { name, value } = e.target;  
    setFormData({ ...formData, [name]: value });  
  };  

  const handleSubmit = (e) => {  
    e.preventDefault();  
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
    // logic to add/edit data  
    // If editingId is set, perform an update, else add a new entry.  
    // After submitting, reset the form and close it  
    setFormData({});  
    setEditingId(null);  
    setShowAddForm(false);  
  };  

  return (  
    <form onSubmit={handleSubmit} className="mb-4 grid grid-cols-1 md:grid-cols-2 gap-4">  
      {activeTab === 'patients' && (  
        <>  
          <div>  
            <label>Name:</label>  
            <input  
              type="text"  
              name="name"  
              value={formData.name || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  
            />  
          </div>  
          <div>  
            <label>Age:</label>  
            <input  
              type="number"  
              name="age"  
              value={formData.age || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

              
            />  
          </div>  
          <div>  
            <label>Gender:</label>  
            <select  
              name="gender"  
              value={formData.gender || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  
 
            >  
              <option value="">Select Gender</option>  
              <option value="Male">Male</option>  
              <option value="Female">Female</option>  
            </select>  
          </div>  
          <div>  
            <label>Contact:</label>  
            <input  
              type="text"  
              name="contact"  
              value={formData.contact || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  
               
            />  
          </div>  
          <div>  
            <label>Condition:</label>  
            <input  
              type="text"  
              name="condition"  
              value={formData.condition || ''}  
              onChange={handleChange}  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  
             
            />  
          </div>  
        </>  
      )}  
      
      {activeTab === 'doctors' && (  
        <>  
          <div>  
            <label>Name:</label>  
            <input  
              type="text"  
              name="name"  
              value={formData.name || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

            />  
          </div>  
          <div>  
            <label>Specialization:</label>  
            <input  
              type="text"  
              name="specialization"  
              value={formData.specialization || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  
 
            />  
          </div>  
          <div>  
            <label>Contact:</label>  
            <input  
              type="text"  
              name="contact"  
              value={formData.contact || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

            
            />  
          </div>  
        </>  
      )}  
      
      {activeTab === 'appointments' && (  
        <>  
          <div>  
            <label>Patient ID:</label>  
            <input  
              type="number"  
              name="patientId"  
              value={formData.patientId || ''}  
              onChange={handleChange}  
              required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

             
            />  
          </div>  
          <div>  
            <label>Doctor ID:</label>  
            <input  
              type="number"  
              name="doctorId"  
              value={formData.doctorId || ''}  
              onChange={handleChange}  
              required             
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

              />  
            </div>  
            <div>  
              <label>Date:</label>  
              <input  
                type="date"  
                name="date"  
                value={formData.date || ''}  
                onChange={handleChange}  
                required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

              />  
            </div>  
            <div>  
              <label>Time:</label>  
              <input  
                type="time"  
                name="time"  
                value={formData.time || ''}  
                onChange={handleChange}  
                required  
              className="mt-1 block w-full py-2 px-3 border focus:outline-none focus:ring-blue-500 focus:border-blue-500 border-gray-300 rounded-md shadow-sm"  

                 
              />  
            </div>  
            <div>  
              <label>Status:</label>  
              <select  
                name="status"  
                value={formData.status || ''}  
                onChange={handleChange}  
                required  
                className="mt-1 block w-full border-gray-300 rounded-md shadow-sm"  
              >  
                <option value="">Select Status</option>  
                <option value="Scheduled">Scheduled</option>  
                <option value="Confirmed">Confirmed</option>  
                <option value="Completed">Completed</option>  
                <option value="Cancelled">Cancelled</option>  
              </select>  
            </div>  
          </>  
        )}  
  
        <div className="mt-4">  
          <button  
            type="submit"  
            className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700"  
          >  
            {formData.id ? 'Update' : 'Add'} {activeTab.slice(0, -1)}  
          </button>  
        </div>  
      </form>  
    );  
  };  
  
  export default Form;  