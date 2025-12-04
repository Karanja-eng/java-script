import React from 'react';  
import { ChevronLeft, ChevronRight } from 'lucide-react';  

const Pagination = ({ activeTab, filteredData }) => {  
  if (activeTab === 'dashboard') return null;  

  const totalResults = filteredData().length;  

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
            Showing <span className="font-medium">1</span> to <span className="font-medium">{totalResults}</span> of{" "}  
            <span className="font-medium">{totalResults}</span> results  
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

export default Pagination;  