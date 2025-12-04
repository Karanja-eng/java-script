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
import SchoolFee from '../subpages/SchoolFee'
import ActivityPaymentPage from '../subpages/Activity'
import TuitionPayment from '../subpages/Tuition';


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
                  ${activeTab === id ? 'bg-blue-400 text-blue-200' : 'hover:bg-blue-200'}`}  
              >  
                  <Icon size={20} />  
                  <span>{label}</span>  
              </button>  
              {openDropdown === id && (  
                  <div className=" flex flex-col gap-1 items-center">  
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
                        <button className='hover:bg-blue-200 rounded '
                             onClick={() => setActiveTab('schoolfee')}> SchoolFee</button>

                        <button className='hover:bg-blue-200 rounded pr-5'
                            onClick={() => setActiveTab('activity')}>Activity</button> 

                        <button className='hover:bg-blue-200 rounded pr-5'
                            onClick={() => setActiveTab('tuition')}>Tuition</button>  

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
        <div className='flex flex-row w-6 '>
            <div className="flex  min-h-screen flex-col justify-items-start w-30 max-h-60 "> 
                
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
                    {activeTab === 'classreports' && <ClassReports />}  
                    {activeTab === 'homeworks' && <Homeworks />}  
                    {activeTab === 'activities' && <Activities />}  
                   
                </div>  
                
            </div> 
            <div>
                <div>{activeTab === 'schoolfee' && <SchoolFee />}
                     {activeTab === 'activity' && <ActivityPaymentPage />}
                     {activeTab === 'tuition' && <TuitionPayment />}
                     {activeTab === 'finances' && <Finances />}
                    {activeTab === 'results' && <Results />}  


                     
                </div>
            </div>

        </div>  )
  
  
  
}
