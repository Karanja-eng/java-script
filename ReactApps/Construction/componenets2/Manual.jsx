import React, { useState } from "react";
import {
  BarChartIcon,
  RectangleHorizontal,
  RectangleVertical,
  Layers,
  BarChartHorizontal,
  Grid,
} from "lucide-react";
import ColumnPage from "./subComponents/Columns/column";
import ColumnApp from "./subComponents/Columns/App.jsx";

import Beampage from "./subComponents/Beams/Beam";
//import ContinuousBeamPage from "./subComponents/Beams/Continuous.jsx";
import StructuralEngineeeringSuite from "./subComponents/Beams/StructuralEngineeeringSuite.jsx";

import Slabpage from "./subComponents/Slabs/Slabs";
import StairsPage from "./subComponents/Stairs/stairs";
import FoundationPage from "./subComponents/Foundations/Foundation.jsx";
import WallPage from "./subComponents/Rwall/RWall.jsx";

function Manualpage() {
  const [activeTab, setActiveTab] = useState("column");
  const [openDropdown, setOpenDropdown] = useState(null); // state for open dropdown

  const TabButton = ({ id, icon: Icon, label }) => (
    <div>
      <button
        onClick={() => {
          setActiveTab(id);
          setOpenDropdown(openDropdown === id ? null : id); // toggle dropdown
        }}
        className={`flex items-center gap-2 p-3 rounded-lg transition-colors  
                ${
                  activeTab === id
                    ? "bg-blue-600 text-white"
                    : "hover:bg-gray-100"
                }`}
      >
        <Icon size={20} />
        <span>{label}</span>
      </button>
      {openDropdown === id && (
        <div className="ml-4 mt-1 flex flex-col">{renderDropdownItems(id)}</div>
      )}
    </div>
  );

  const renderDropdownItems = (id) => {
    switch (id) {
      case "column":
        return (
          <>
            <button onClick={() => setActiveTab("Axially")}>
              Axially Loaded
            </button>
            <button onClick={() => setActiveTab("Uni/Bi-axially")}>
              Uni/BI-Axially Loaded
            </button>

            <button onClick={() => setActiveTab("Inclined")}>Inclined</button>
          </>
        );
      case "beam":
        return (
          <>
            <button onClick={() => setActiveTab("Simly Supported")}>
              Simply Supported
            </button>
            <button onClick={() => setActiveTab("Continuous")}>
              Continuous
            </button>
            <button onClick={() => setActiveTab("Contilever")}>
              Contilever
            </button>
            <button onClick={() => setActiveTab("Curved")}>Curved</button>
          </>
        );
      case "slab":
        return (
          <>
            <button onClick={() => setActiveTab("oneway")}>One Way</button>
            <button onClick={() => setActiveTab("twoway")}>Two way</button>
            <button onClick={() => setActiveTab("ribbed")}>Ribbed</button>
            <button onClick={() => setActiveTab("contilever")}>
              Contilever
            </button>
            <button onClick={() => setActiveTab("waffle")}>Waffle</button>
            <button onClick={() => setActiveTab("Flat")}>Flat</button>
          </>
        );
      case "stairs":
        return (
          <>
            <button onClick={() => setActiveTab("Longitudinal")}>
              Longitudinal
            </button>
            <button onClick={() => setActiveTab("Contilever")}>
              Contilever
            </button>
          </>
        );
      case "foundation":
        return (
          <>
            <button className="" onClick={() => setActiveTab("Pad")}>
              Pad
            </button>
            <button
              className=""
              onClick={() => setActiveTab("Combined Footing")}
            >
              Cmbined Footing
            </button>
            <button onClick={() => setActiveTab("combined Strip")}>
              Combined Strip
            </button>
            <button onClick={() => setActiveTab("Isolated Base")}>
              Isolated Base
            </button>
            <button onClick={() => setActiveTab("Isolated Eccentric")}>
              Isolated Eccentric
            </button>
            <button onClick={() => setActiveTab("Pile Caps")}>Pile Caps</button>
          </>
        );
      case "retaining":
        return (
          <>
            <button className="" onClick={() => setActiveTab("Contilever")}>
              Contilever
            </button>
            <button className="" onClick={() => setActiveTab("Circular Tanks")}>
              Circular Tanks
            </button>
            <button onClick={() => setActiveTab("Counter Fort")}>
              CounterFort
            </button>
            <button onClick={() => setActiveTab("Rectangular Tank")}>
              Rectangular Tank
            </button>
          </>
        );
      case "walls":
        return (
          <>
            <button onClick={() => setActiveTab("Plain Stocky")}>
              Plain Stocky
            </button>
            <button onClick={() => setActiveTab("Plain Slender")}>
              Plain Slender
            </button>
            <button onClick={() => setActiveTab("RC Slender")}>
              RC Slender
            </button>
            <button onClick={() => setActiveTab("Unbraced")}>Unbraced</button>
            <button onClick={() => setActiveTab("Combined Load")}>
              Combined Load
            </button>
            <button onClick={() => setActiveTab("Design Charts")}>
              Design Charts
            </button>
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
        <TabButton id="walls" icon={BarChartHorizontal} label="Walls" />
        <TabButton id="retaining" icon={BarChartHorizontal} label="R-Walls" />
      </div>
      <div className="flex-grow p-4">
        {activeTab === "column" && <ColumnPage />}
        {activeTab === "beam" && <Beampage />}
        {activeTab === "slab" && <Slabpage />}
        {activeTab === "stairs" && <StairsPage />}
        {activeTab === "foundation" && <FoundationPage />}
        {activeTab === "walls" && <WallPage />}
        {/* Add detail pages conditionally based on active tab if needed */}

        {/* Example: */}

        {/* Columns: */}

        {activeTab === "Axially" && <div>Axially Loaded</div>}
        {activeTab === "Uni/Bi-axially" && <ColumnApp />}

        {activeTab === "Inclined" && <div>Inclined</div>}

        {/* Beams: */}
        {activeTab === "Continuous" && <StructuralEngineeeringSuite />}

        {activeTab === "Simply Supported" && <div>Simply Supported</div>}
        {activeTab === "Contilever" && <div>Contilever</div>}
        {activeTab === "Curved" && <div>Curved</div>}

        {/* Slabs: */}

        {activeTab === "Two Way" && <div>Two Way</div>}
        {activeTab === "One Way" && <div>One Way</div>}
        {activeTab === "Contilever" && <div>Contilever</div>}
        {activeTab === "Flat" && <div>Flat</div>}
        {activeTab === "Ribbed" && <div>Ribbed</div>}
        {activeTab === "Waffle" && <div>Waffle</div>}

        {/* Stairs: */}

        {activeTab === "Longitudinal" && <div>Longitudinal</div>}
        {activeTab === "Contilever" && <div>Contilever</div>}

        {/* Foundations: */}

        {activeTab === "Pad" && <div>Pad</div>}
        {activeTab === "Combined Footing" && <div>Combined Footing</div>}
        {activeTab === "Combined Strip" && <div>Combined Strip</div>}
        {activeTab === "Isolated Base" && <div>Isolated Base</div>}
        {activeTab === "Isolated Eccentric" && <div>Isolated Eccentric</div>}
        {activeTab === "Pile Caps" && <div>Pile Caps</div>}

        {/* Wals: */}

        {activeTab === "Plain Stocky" && <div>Plain Stocky</div>}
        {activeTab === "Plain Slender" && <div>Plain Slender</div>}
        {activeTab === "RC Slender" && <div>RC Slender</div>}
        {activeTab === "Unbraced" && <div>Unbraced</div>}
        {activeTab === "Combined Load" && <div>Combined Load</div>}
        {activeTab === "Design Charts" && <div>Design Charts</div>}

        {/*Retaining Wals: */}

        {activeTab === "Contilever" && <div>Contilever</div>}
        {activeTab === "CounterFort" && <div>CounterFort</div>}
        {activeTab === "Circular Tanks" && <div>Circular Tanks</div>}
        {activeTab === "Rectangular Tanks" && <div>Rectangular Tanks</div>}

        {/* Repeat for other detail pages */}
      </div>
    </div>
  );
}

export default Manualpage;
