import React from 'react';  

const Tabs = ({ activeTab, setActiveTab }) => (  
  <div className="flex border-b border-gray-200 mb-4">  
    {['dashboard', 'students', 'teachers', 'appointments', 'Grades','Payments'].map(tab => (  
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

export default Tabs;  