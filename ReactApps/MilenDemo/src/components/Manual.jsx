import React, { useState } from 'react';  
import {   
    BarChartIcon,   
    RectangleHorizontal,   
    RectangleVertical,   
    Layers,   
    BarChartHorizontal,   
      
    Grid   
} from 'lucide-react';  
import ColumnPage from './subComponents/column';  
import Beampage from './subComponents/Beam';  
import Slabpage from './subComponents/Slabs';  
import StairsPage from './subComponents/stairs';  
import FoundationPage from './subComponents/Foundation.jsx';  
import WallPage from './subComponents/RWall.jsx';  

function Manualpage() {  
    const [activeTab, setActiveTab] = useState('column');  
    const [openDropdown, setOpenDropdown] = useState(null); // state for open dropdown  

    const TabButton = ({ id, icon: Icon, label }) => (  
        <div>  
            <button  
                onClick={() => {  
                    setActiveTab(id);  
                    setOpenDropdown(openDropdown === id ? null : id); // toggle dropdown  
                }}  
                className={`flex items-center gap-2 p-3 rounded-lg transition-colors  
                ${activeTab === id ? 'bg-blue-600 text-white' : 'hover:bg-gray-100'}`}  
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
            case 'column':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('columnDetail1')}>Column Detail 1</button>  
                        <button onClick={() => setActiveTab('columnDetail2')}>Column Detail 2</button>  
                    </>  
                );  
            case 'beam':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('beamDetail1')}>Beam Detail 1</button>  
                        <button onClick={() => setActiveTab('beamDetail2')}>Beam Detail 2</button>  
                    </>  
                );  
            case 'slab':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('slabDetail1')}>One Way</button>  
                        <button onClick={() => setActiveTab('slabDetail2')}>Two way</button>  
                    </>  
                );  
            case 'stairs':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('stairsDetail1')}>Stairs Detail 1</button>  
                        <button onClick={() => setActiveTab('stairsDetail2')}>Stairs Detail 2</button>  
                    </>  
                );  
            case 'foundation':  
                return (  
                    <>  
                        <button className='' onClick={() => setActiveTab('foundationDetail1')}>Rectangular Foundation</button>  
                        <button className='' onClick={() => setActiveTab('foundationDetail2')}>Square Foundation</button>  
                    </>  
                );  
            case 'walls':  
                return (  
                    <>  
                        <button onClick={() => setActiveTab('wallsDetail1')}>R-Wall Detail 1</button>  
                        <button onClick={() => setActiveTab('wallsDetail2')}>R-Wall Detail 2</button>  
                    </>  
                );  
            default:  
                return null;  
        }  
    };  

    return (  
        <div className="flex h-screen bg-gray-50">  
            <div className="w-64 bg-slate-400 border-r p-4 flex flex-col gap-2">  
                <TabButton id="column" icon={RectangleVertical} label="Column" />  
                <TabButton id="beam" icon={RectangleHorizontal} label="Beam" />  
                <TabButton id="slab" icon={Layers} label="Slab" />  
                <TabButton id="stairs" icon={BarChartIcon} label="Stairs" />  
                <TabButton id="foundation" icon={Grid} label="Foundation" />  
                <TabButton id="walls" icon={BarChartHorizontal} label="R-Walls" />  
            </div>  
            <div className="flex-grow p-4">  
                {activeTab === "column" && <ColumnPage />}  
                {activeTab === 'beam' && <Beampage />}  
                {activeTab === 'slab' && <Slabpage />}  
                {activeTab === 'stairs' && <StairsPage />}  
                {activeTab === 'foundation' && <FoundationPage />}  
                {activeTab === 'walls' && <WallPage />}  
                {/* Add detail pages conditionally based on active tab if needed */}  
                {/* Example: */}  
                {activeTab === 'columnDetail1' && <div>Column Detail 1 Content</div>}  
                {activeTab === 'columnDetail2' && <div>Column Detail 2 Content</div>}  
                {/* Repeat for other detail pages */}  
            </div>  
        </div>  
    );  
}  

export default Manualpage;