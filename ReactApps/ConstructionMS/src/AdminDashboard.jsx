import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';

// Admin dashboard for managing clients and documents
function AdminDashboard() {
  const [projects, setProjects] = useState([]);

  useEffect(() => {
    // Fetch projects for admin
    fetch('/api/projects')
      .then(res => res.json())
      .then(data => setProjects(data))
      .catch(err => console.error('Error fetching projects:', err));
  }, []);

  const handleImageUpload = async (e, projectId) => {
    const formData = new FormData();
    formData.append('image', e.target.files[0]);
    try {
      await fetch(`/api/projects/${projectId}/image`, {
        method: 'POST',
        body: formData
      });
      alert('Image uploaded successfully!');
    } catch (err) {
      console.error('Error uploading image:', err);
    }
  };

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-3xl font-bold mb-4">Admin Dashboard</h1>
      <Link to="/clients" className="bg-blue-600 text-white px-4 py-2 rounded mb-4 inline-block">
        Manage Clients
      </Link>
      <h2 className="text-2xl font-semibold mb-2">Manage Projects</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {projects.map(project => (
          <div key={project.id} className="border rounded-lg p-4 shadow-lg">
            <h3 className="text-xl font-semibold">{project.name}</h3>
            <input
              type="file"
              accept="image/*"
              onChange={(e) => handleImageUpload(e, project.id)}
              className="mt-2"
            />
          </div>
        ))}
      </div>
    </div>
  );
}

export default AdminDashboard;