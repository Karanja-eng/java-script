import React, { useState }  from 'react';
import { NavLink, Link } from 'react-router-dom';
 
import {   
    BarChartIcon,   
    RectangleHorizontal,   
    RectangleVertical,   
    Layers,   
    BarChartHorizontal,
       
      
    Grid,   
    ArrowLeft
} from 'lucide-react';  
import Payments from '../pages/Payments';  
import Finances from '../pages/Finances';  
import ClassReports from '../pages/ClassReports';  
import Homeworks from '../pages/Homeworks';  
import Results from '../pages/Results';  
import Activities from '../pages/Activities';  

import { useNavigate } from 'react-router-dom';




export default function Sidebar() {
   const [activeTab, setActiveTab] = useState('payments');  
   const [openDropdown, setOpenDropdown] = useState('')
   const navigate = useNavigate()
  
      const TabButton = ({ id, icon: Icon, label }) => (  
          <div >  
              <button  
                  onClick={() => {  
                      setActiveTab(id);  
                      setOpenDropdown(openDropdown === id ? null : id); // toggle dropdown  
                  }}  
                  className={`flex items-center gap-2 p-3 rounded-lg transition-colors  
                  ${activeTab === id ? 'bg-blue-400 text-white' : 'hover:bg-blue-200'}`}  
              >  
                  <Icon size={20} />  
                  <span>{label}</span>  
              </button>  
              {openDropdown === id && (  
                  <div className="ml-4 mt-1 flex flex-col">  
                      {renderDropdownItems(id)}  
                  </div>  
              )}  
          </div>  
      );  
      const renderDropdownItems = (id) => {  
        switch (id) {  
            case 'payments':  
                return (  
                    <div className='flex flex-col justify-center gap-1'>
                        <button className='hover:bg-white rounded '
                             onClick={() => navigate('/schoolfee')}>SchoolFee</button>

                        <button className='hover:bg-white rounded pr-5'
                            onClick={() => navigate('/activityfee')}>Activity</button> 

                        <button className='hover:bg-white rounded pr-5'
                            onClick={() => navigate('/tuitionfee')}>Tuition</button>  

                    </div> 
                );  
            case 'finances':  
                return (  
                    <div className='flex flex-col justify-center gap-1'>
                        <button className='hover:bg-white rounded'
                             onClick={() => setActiveTab('financesDetail1')}>ViewStatement</button>  
                        <button className='hover:bg-white rounded'
                            onClick={() => setActiveTab('financesDetail2')}>DownloadStatement</button>  
                    </div>  
                );  
            case 'classreports':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('classreportsDetail1')}>One Way</button>  
                        <button onClick={() => setActiveTab('classreportsDetail2')}>Two way</button>  
                    </>  
                );  
            case 'homeworks':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('homeworksDetail1')}>homeworks Detail 1</button>  
                        <button onClick={() => setActiveTab('homeworksDetail2')}>homeworks Detail 2</button>  
                    </>  
                );  
            case 'results':  
                return (  
                    <>  
                        <button className='' onClick={() => setActiveTab('resultsDetail1')}>Rectangular results</button>  
                        <button className='' onClick={() => setActiveTab('resultsDetail2')}>Square results</button>  
                    </>  
                );  
            case 'activities':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('activitiesDetail1')}>R-Wall Detail 1</button>  
                        <button onClick={() => setActiveTab('activitiesDetail2')}>R-Wall Detail 2</button>  
                    </>  
                );  
            default:  
                return null;  
        }  
    };  

    return (  
        <div className="flex  min-h-screen flex-col bg-blue-300"> 
            
            <div className="w-min-screen rounded border-r-4  flex flex-col gap-3">  
                <TabButton id="payments" icon={RectangleVertical} label="payments" />  
                <TabButton id="finances" icon={RectangleHorizontal} label="Finances" />  
                <TabButton id="classreports" icon={Layers} label="Classreports" />  
                <TabButton id="homeworks" icon={BarChartIcon} label="Homeworks" />  
                <TabButton id="results" icon={Grid} label="Results" />  
                <TabButton id="activities" icon={BarChartHorizontal} label="Activities" />  
            </div>  
            <div className="flex-grow p-4">  
                {activeTab === "payments" && <Payments />}  
                {activeTab === 'finances' && <Finances />}  
                {activeTab === 'classreports' && <ClassReports />}  
                {activeTab === 'homeworks' && <Homeworks />}  
                {activeTab === 'results' && <Results />}  
                {activeTab === 'activities' && <Activities />}  
                {/* Add detail pages conditionally based on active tab if needed */}  
                {/* Example: */}  
                {activeTab === 'paymentsDetail1' && <div>payments Detail 1 Content</div>}  
                {activeTab === 'columnDetail2' && <div>Column Detail 2 Content</div>}  
                {/* Repeat for other detail pages */}  
            </div>  
        </div>  )
  
  
  
}
