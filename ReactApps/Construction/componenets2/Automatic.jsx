import React, { useState, useRef } from "react";
import { Camera, Save, Edit3, FileText, Layout, Grid } from "lucide-react";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";
import OpenCVApp from "./subComponents/Autamtic/OpenCVmodel";
import YoloApp from "./subComponents/Autamtic/Yolomodel";

function AutomaticPage() {
  const [activeTab, setActiveTab] = useState("scan");
  const [scanData, setScanData] = useState(null);
  const canvasRef = useRef(null);

  const bendingMomentData = [
    { position: 0, moment: 0 },
    { position: 2, moment: -20 },
    { position: 4, moment: -35 },
    { position: 6, moment: -20 },
    { position: 8, moment: 0 },
  ];

  const handleScan = () => {
    // This would integrate with your neural network for plan interpretation
    return <p> Scanning in progress</p>;
  };

  const TabButton = ({ id, icon: Icon, label }) => (
    <button
      onClick={() => setActiveTab(id)}
      className={`flex items-center  gap-2 p-3 rounded-lg transition-colors
            ${
              activeTab === id ? "bg-blue-600 text-white" : "hover:bg-gray-100"
            }`}
    >
      <Icon size={20} />
      <span>{label}</span>
    </button>
  );

  return (
    <>
      <div className="flex h-screen bg-gray-50">
        {/* Sidebar */}
        <div className="w-64 bg-slate-400 border-r p-4 flex flex-col gap-2">
          <TabButton id="scan" icon={Camera} label="Scan Plans" />
          <TabButton id="YoloDetection" icon={Camera} label="YoloDetection" />
          <TabButton
            id="OpenCvDetection"
            icon={Camera}
            label="OpenCvDetection"
          />

          <TabButton id="analysis" icon={FileText} label="Analysis" />
          <TabButton id="design" icon={Grid} label="Member Design" />
          <TabButton id="drawing" icon={Edit3} label="Drawing" />
        </div>

        {/* Main Content */}
        <div className="flex-1 p-6">
          {activeTab === "scan" && (
            <div className="w-full">
              <div>
                <h1 className="font-mono ">Plan Scanner</h1>
              </div>
              <div>
                <div className="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center">
                  <button
                    onClick={handleScan}
                    className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
                  >
                    <Camera className="inline-block mr-2" size={20} />
                    Scan Architectural Plans
                  </button>
                </div>
              </div>
            </div>
          )}
          {activeTab === "YoloDetection" && <YoloApp />}
          {activeTab === "OpenCvDetection" && <OpenCVApp />}

          {activeTab === "analysis" && (
            <div className="space-y-6">
              <div>
                <div>
                  <h1>Structural Analysis</h1>
                </div>
                <div>
                  <div className="h-64">
                    <LineChart
                      width={600}
                      height={200}
                      data={bendingMomentData}
                    >
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis dataKey="position" label="Position (m)" />
                      <YAxis label="Moment (kN-m)" />
                      <Tooltip />
                      <Line type="monotone" dataKey="moment" stroke="#2563eb" />
                    </LineChart>
                  </div>
                </div>
              </div>
            </div>
          )}

          {activeTab === "design" && (
            <div>
              <div>
                <h1>Member Design</h1>
              </div>
              <div>
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <h3 className="font-medium">Beam Properties</h3>
                    {/* Add beam design inputs here */}
                  </div>
                  <div className="space-y-2">
                    <h3 className="font-medium">Reinforcement Details</h3>
                    {/* Add reinforcement calculation results here */}
                  </div>
                </div>
              </div>
            </div>
          )}

          {activeTab === "drawing" && (
            <div>
              <div>
                <h1>CAD Drawing</h1>
              </div>
              <div>
                <canvas
                  ref={canvasRef}
                  width={800}
                  height={600}
                  className="border border-gray-300 rounded-lg"
                />
                <div className="mt-4 flex gap-2">
                  <button className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700">
                    <Save className="inline-block mr-2" size={20} />
                    Save Drawing
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </>
  );
}

export default AutomaticPage;
