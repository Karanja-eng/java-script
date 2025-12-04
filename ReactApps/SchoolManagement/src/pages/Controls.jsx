import React from 'react';  
import { Search, Plus } from 'lucide-react';  

const Controls = ({ activeTab, searchTerm, setSearchTerm, setShowAddForm }) => {  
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
        onClick={() => setShowAddForm(prev => !prev)}  
        className="px-4 py-2 bg-blue-600 text-white rounded-md inline-flex items-center hover:bg-blue-700"  
      >  
        <Plus size={18} className="mr-1" />   
        Add {activeTab.slice(0, -1)}  
      </button>  
    </div>  
  );  
};  

export default Controls;  