import React,{ useState } from 'react'
import { BarChartIcon, RectangleHorizontal, RectangleVertical,Layers, BarChartHorizontal,Square, Grid} from 'lucide-react'
import ColumnPage from './subComponents/column';
import Beampage from './subComponents/Beam';
import Slabpage from './subComponents/Slabs';
import StairsPage from './subComponents/stairs';
import FoundationPage from './subComponents/Foundation.jsx'
import WallPage from './subComponents/RWall.jsx';

function Manualpage(){
    const [activeTab, setActiveTab] = useState('column')

    const TabButton = ({ id, icon: Icon, label }) => (
        <button
          onClick={() => setActiveTab(id)}
          className={`flex items-center  gap-2 p-3 rounded-lg transition-colors
            ${activeTab === id ? 'bg-blue-600 text-white' : 'hover:bg-gray-100'}`}
        >
          <Icon size={20} />
          <span>{label}</span>
        </button>
      );
      return(

      <div className="flex h-screen bg-gray-50">
           
      
      <div className="w-64 bg-slate-400 border-r p-4 flex flex-col gap-2">
        <TabButton id="column" icon={RectangleVertical} label="Column" />
        <TabButton id="beam" icon={RectangleHorizontal} label="Beam" />
        <TabButton id="slab" icon={Layers} label="Slab" />
        <TabButton id="stairs" icon={BarChartIcon} label="Stairs" />
        <TabButton id="foundation" icon={Grid} label="Foundation" />
        <TabButton id="walls" icon={BarChartHorizontal} label="R-Walls" />
        

      </div>
      <div className=''>
        {activeTab === "column" && <ColumnPage />}
        {activeTab === 'beam' && <Beampage />}
        {activeTab === 'slab' && <Slabpage />}
        {activeTab === 'stairs' && <StairsPage />}
        {activeTab == 'foundation' && <FoundationPage />}
        {activeTab == 'walls' && <WallPage />}


      </div>
      </div>
      )
}
export default Manualpage