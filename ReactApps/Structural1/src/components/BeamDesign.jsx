import React, { useState, useEffect } from "react";

function BeamDesign({ gridConfig, onBeamSelect }) {
  const [selectedBeam, setSelectedBeam] = useState(null);
  const [momentDistribution, setMomentDistribution] = useState(null);

  const handleBeamSelect = (type, index) => {
    setSelectedBeam({ type, index });
    fetch("http://localhost:5000/calculate-beam-load", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ gridConfig, beamType: type, beamIndex: index }),
    })
      .then((response) => response.json())
      .then((data) => {
        onBeamSelect(data);
        return fetch("http://localhost:5000/moment-distribution", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            gridConfig,
            beamType: type,
            beamIndex: index,
            loadData: data,
          }),
        });
      })
      .then((response) => response.json())
      .then((mdData) => setMomentDistribution(mdData))
      .catch((error) =>
        console.error("Error calculating beam load or distribution:", error)
      );
  };

  const renderLoadDiagram = (beam) => {
    if (!beam) return null;
    const { type, index, length, load, totalLoad } = beam;
    const isHorizontal = type === "row";
    const beamLength = isHorizontal
      ? gridConfig.rows > index
        ? gridConfig.cols * (gridConfig.panels[`${index}-0`]?.width || 1)
        : 0
      : gridConfig.cols > index
      ? gridConfig.rows * (gridConfig.panels[`0-${index}`]?.length || 1)
      : 0;
    const maxMoment = (totalLoad * length) / 8; // Max moment for UDL at midspan
    const pointLoadMoment = 50 * (6 - 4); // Example point load moment at 6m (from image)
    const supportMoments = momentDistribution?.finalMoments || [0, -35.19, 0]; // Example from image

    // Generate intermediate points for parabolic UDL BMD
    const udlPoints = [];
    for (let x = 0; x <= beamLength; x += 0.5) {
      const m = maxMoment * (1 - Math.pow((2 * x) / beamLength - 1, 2)); // Parabolic curve
      udlPoints.push({ x, y: m });
    }

    // Point load BMD (triangle from 4m to 6m)
    const pointLoadPoints = [];
    for (let x = 4; x <= 6; x += 0.5) {
      const m = x <= 4 ? 0 : (50 * (x - 4)) / (6 - 4); // Triangle up to 6m
      pointLoadPoints.push({ x, y: m });
    }

    // SFD for UDL (slanted) and point load (horizontal jump)
    const shearPoints = [];
    shearPoints.push({ x: 0, y: 10 * 4 }); // UDL shear up to 4m
    shearPoints.push({ x: 4, y: 10 * 4 });
    shearPoints.push({ x: 4, y: 10 * 4 - 50 }); // Point load drop at 6m
    shearPoints.push({ x: 6, y: 10 * 4 - 50 });
    shearPoints.push({ x: beamLength, y: -40.97 }); // Example end shear

    return (
      <div style={{ marginTop: "20px" }}>
        <h4>
          Beam {type === "row" ? `B${index + 1}` : `C${index + 1}`} Load Diagram
        </h4>
        <svg width={beamLength * 50} height="300">
          {/* Beam Line */}
          <line
            x1="0"
            y1="50"
            x2={beamLength * 50}
            y2="50"
            stroke="black"
            strokeWidth="2"
          />
          {/* Support A and C */}
          <text x="0" y="70" textAnchor="middle">
            A
          </text>
          <text x={beamLength * 50} y="70" textAnchor="middle">
            C
          </text>
          {/* UDL BMD (Parabolic) */}
          <polyline
            points={udlPoints.map((p) => `${p.x * 50},${150 - p.y}`).join(" ")}
            fill="none"
            stroke="blue"
            strokeWidth="1"
          />
          {/* Point Load BMD (Triangle) */}
          <polyline
            points={pointLoadPoints
              .map((p) => `${p.x * 50},${150 - p.y}`)
              .join(" ")}
            fill="none"
            stroke="green"
            strokeWidth="1"
          />
          {/* Support Moments (Straight Lines) */}
          {supportMoments.map((m, i) => (
            <line
              key={i}
              x1={(i * (beamLength * 50)) / (supportMoments.length - 1)}
              y1={150 - m}
              x2={(i * (beamLength * 50)) / (supportMoments.length - 1)}
              y2={150}
              stroke="red"
              strokeWidth="1"
            />
          ))}
          {/* SFD */}
          <polyline
            points={shearPoints
              .map((p) => `${p.x * 50},${250 - p.y}`)
              .join(" ")}
            fill="none"
            stroke="purple"
            strokeWidth="1"
          />
          {/* Labels */}
          <text
            x={beamLength * 25}
            y="130"
            textAnchor="middle"
          >{`Max UDL Moment: ${maxMoment.toFixed(2)} kNm`}</text>
          <text
            x={5 * 50}
            y="130"
            textAnchor="middle"
          >{`Point Load Moment: ${pointLoadMoment.toFixed(2)} kNm`}</text>
          {supportMoments.map((m, i) => (
            <text
              key={i}
              x={(i * (beamLength * 50)) / (supportMoments.length - 1)}
              y={140 - m}
              textAnchor="middle"
            >
              {m.toFixed(2)}
            </text>
          ))}
          <text
            x={beamLength * 25}
            y="230"
            textAnchor="middle"
          >{`Shear: ${shearPoints[0].y.toFixed(2)} kN`}</text>
        </svg>
      </div>
    );
  };

  return (
    <div className="beam-design">
      <h3>Select Beam for Design</h3>
      <div>
        <label>Horizontal Beams (B):</label>
        {Array.from({ length: gridConfig.rows }, (_, i) => (
          <button key={`h-${i}`} onClick={() => handleBeamSelect("row", i)}>
            B{i + 1}
          </button>
        ))}
      </div>
      <div>
        <label>Vertical Beams (C):</label>
        {Array.from({ length: gridConfig.cols }, (_, i) => (
          <button key={`v-${i}`} onClick={() => handleBeamSelect("col", i)}>
            C{i + 1}
          </button>
        ))}
      </div>
      {renderLoadDiagram(selectedBeam)}
    </div>
  );
}

export default BeamDesign;
