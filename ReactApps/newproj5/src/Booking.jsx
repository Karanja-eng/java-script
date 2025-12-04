import React, { useState } from 'react';
import ChatInterface from './chatinterface';

function Booking() {
  const [formData, setFormData] = useState({
    name: '',
    date: '',
    time: '',
    appointmentType: 'shop',
    image: null,
  });

  const handleChange = (e) => {
    const { name, value, files } = e.target;
    if (name === "image") {
      setFormData({ ...formData, image: files[0] });
    } else {
      setFormData({ ...formData, [name]: value });
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    // Create a booking message with the form data
    const message = `Booking Request:
Name: ${formData.name}
Date: ${formData.date}
Time: ${formData.time}
Appointment: ${formData.appointmentType === 'home' ? 'Home Visit' : 'Visit Shop'}
${formData.image ? "Image attached: " + formData.image.name : "No image attached."}`;

    // Option 1: Send via Email using a mailto link
    const email = "artist@example.com"; // replace with the artist's email
    const subject = encodeURIComponent("New Booking Request");
    const body = encodeURIComponent(message);
    window.location.href = `mailto:${email}?subject=${subject}&body=${body}`;

    // Option 2: Alternatively, send via WhatsApp by uncommenting the lines below:
    // const whatsappNumber = "1234567890"; // include country code, e.g., "15551234567"
    // window.open(`https://wa.me/${whatsappNumber}?text=${encodeURIComponent(message)}`, '_blank');
  };

  return (
    <div className="mt-8 max-w-lg mx-auto">
      <h2 className="text-3xl font-bold mb-6 text-center animate-fadeInDown font-barricito">Booking</h2>
      <form onSubmit={handleSubmit} className="space-y-4 animate-fadeInUp">
        <div>
          <label className="block mb-1">Name</label>
          <input 
            type="text" 
            name="name" 
            required
            value={formData.name}
            onChange={handleChange}
            className="w-full p-2 rounded bg-red-900 border border-gray-700 focus:outline-none focus:border-yellow-500"
          />
        </div>
        <div>
          <label className="block mb-1">Date</label>
          <input 
            type="date" 
            name="date" 
            required
            value={formData.date}
            onChange={handleChange}
            className="w-full p-2 rounded bg-red-900 border border-gray-700 focus:outline-none focus:border-yellow-500"
          />
        </div>
        <div>
          <label className="block mb-1">Time</label>
          <input 
            type="time" 
            name="time" 
            required
            value={formData.time}
            onChange={handleChange}
            className="w-full p-2 rounded bg-red-900 border border-gray-700 focus:outline-none focus:border-yellow-500"
          />
        </div>
        <div>
          <span className="block mb-1">Appointment Type</span>
          <div className="flex space-x-4">
            <label className="flex items-center">
              <input 
                type="radio" 
                name="appointmentType" 
                value="home" 
                checked={formData.appointmentType === 'home'}
                onChange={handleChange}
                className="mr-2 "
              />
              Home Visit
            </label>
            <label className="flex items-center">
              <input 
                type="radio" 
                name="appointmentType" 
                value="shop" 
                checked={formData.appointmentType === 'shop'}
                onChange={handleChange}
                className="mr-2"
              />
              Visit Shop
            </label>
          </div>
        </div>
        <div>
          <label className="block mb-1">
            Upload Desired Tattoo/Piercing Image
          </label>
          <input 
            type="file" 
            name="image" 
            accept="image/*"
            onChange={handleChange}
            className="w-full p-2 bg-red-950 border border-gray-700 rounded"
          />
          <p className="text-sm mt-1">
            Or choose from <a href="https://www.pinterest.com" target="_blank" rel="noopener noreferrer" className="text-red-500 font-bold underline">Pinterest.</a>
          </p>
        </div>
        <button 
          type="submit" 
          className="w-full bg-red-900 text-black font-bold py-2 rounded-full transition transform hover:scale-105"
        >
          Submit Booking
        </button>
      </form>
      
      {/* Chat Interface */}
      <div className='flex flex-col'>
        <h3 className='text-2xl font-bold mb-4 text-center font-mono'>
          Chat with The Artist
        </h3>
        <ChatInterface />
      </div>
    </div>
  );
}

export default Booking;
