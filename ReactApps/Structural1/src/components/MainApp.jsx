import React, { useState } from "react";
import GridCanvas from "../components/GridCanvas";
import InputForm from "../components/InputForm";
import BeamDesign from "../components/BeamDesign";
import ResultsDisplay from "../components/ResultsDisplay";
import "./ap.css";

function App() {
  const [gridConfig, setGridConfig] = useState({
    rows: 2,
    cols: 2,
    panels: {},
  });
  const [buildingType, setBuildingType] = useState("residential");
  const [beamResults, setBeamResults] = useState(null);
  const [columnResults, setColumnResults] = useState(null);
  const [slabClassifications, setSlabClassifications] = useState(null);
  const [columnClassifications, setColumnClassifications] = useState(null);
  const [errorMessage, setErrorMessage] = useState("");

  const handleGridUpdate = (rows, cols, panels) => {
    setGridConfig({ rows, cols, panels });
  };

  const handleFormSubmit = async () => {
    if (!gridConfig.panels || Object.keys(gridConfig.panels).length === 0) {
      setErrorMessage(
        "Please set dimensions for at least one panel before calculating."
      );
      return;
    }
    try {
      const response = await fetch("http://localhost:wee/calculate-loads", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ gridConfig, buildingType }),
      });
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(
          errorData.error || `HTTP error! status: ${response.status}`
        );
      }
      const data = await response.json();
      setBeamResults(data.beamResults);
      setColumnResults(data.columnResults);
      setSlabClassifications(data.slabClassifications);
      setColumnClassifications(data.columnClassifications);
      setErrorMessage("");
    } catch (error) {
      console.error("Error calculating loads:", error.message);
      setErrorMessage(error.message);
    }
  };

  return (
    <div className="App">
      <h1>Slab Design App</h1>
      <div className="container">
        <GridCanvas gridConfig={gridConfig} onGridUpdate={handleGridUpdate} />
        <InputForm
          buildingType={buildingType}
          onBuildingTypeChange={setBuildingType}
          onSubmit={handleFormSubmit}
          gridConfig={gridConfig}
        />
        {Object.keys(gridConfig.panels).length > 0 && (
          <BeamDesign gridConfig={gridConfig} onBeamSelect={setBeamResults} />
        )}
        {errorMessage && <div style={{ color: "red" }}>{errorMessage}</div>}
        {(beamResults ||
          columnResults ||
          slabClassifications ||
          columnClassifications) && (
          <ResultsDisplay
            beamResults={beamResults}
            columnResults={columnResults}
            slabClassifications={slabClassifications}
            columnClassifications={columnClassifications}
          />
        )}
      </div>
    </div>
  );
}

export default App;
