import React, { useState, useEffect } from "react";
import axios from "axios";

const DesignSlabs = () => {
  const [slabData, setSlabData] = useState({});
  const [selectedSlab, setSelectedSlab] = useState("");
  const [width, setWidth] = useState(7200); // L_x
  const [height, setHeight] = useState(6000); // L_y
  const [load, setLoad] = useState(0);
  const [spanType, setSpanType] = useState("");
  const [continuity, setContinuity] = useState("");

  useEffect(() => {
    axios
      .get("http://localhost:8000/slab_design")
      .then((response) => {
        setSlabData(response.data);
        if (Object.keys(response.data).length > 0) {
          const firstKey = Object.keys(response.data)[0];
          const slabKey = `${firstKey}-${
            parseInt(firstKey) + 1
          }${String.fromCharCode(firstKey.charCodeAt(1) + 1)}`;
          setSelectedSlab(slabKey);
          setWidth(response.data[firstKey].width);
          setHeight(response.data[firstKey].height);
          analyzeSpan(firstKey, response.data[firstKey]);
        }
      })
      .catch((error) => console.error("Error fetching slab data:", error));
  }, []);

  const analyzeSpan = (baseKey, dim) => {
    const lx = dim.width / 1000; // Convert to meters
    const ly = dim.height / 1000; // Convert to meters
    const ratio = ly / lx;

    if (ratio > 2) {
      setSpanType("One-Way");
      setContinuity("N/A"); // To be updated with moment distribution later
    } else {
      setSpanType("Two-Way");
      // Simplified continuity check (expand with adjacent panel data later)
      setContinuity("Interior Panel"); // Default; adjust based on adjacency
    }
  };

  const handleSubmit = () => {
    const baseKey = selectedSlab.split("-")[0];
    const data = { id: baseKey, width, height };
    axios
      .post("http://localhost:8000/slab_design", data)
      .then((response) => {
        setLoad(response.data.load);
        analyzeSpan(baseKey, { width, height });
      })
      .catch((error) => console.error("Error designing slab:", error));
  };

  const calculateTwoWayMoments = (lx, ly) => {
    // BS 8110 Table 3.12 coefficients (simplified for interior panel, one-way continuous)
    const alpha_x = 0.024; // Moment coefficient for short span
    const alpha_y = 0.036; // Moment coefficient for long span
    const totalLoad = load / (lx * ly); // kN/m² (assume load is total kN)
    const m_x = alpha_x * totalLoad * lx * lx;
    const m_y = alpha_y * totalLoad * ly * ly;
    return { m_x, m_y };
  };

  return (
    <div className="design-page">
      <h3>Design Slabs</h3>
      <select
        value={selectedSlab}
        onChange={(e) => {
          setSelectedSlab(e.target.value);
          const baseKey = e.target.value.split("-")[0];
          const dim = slabData[baseKey] || { width: 7200, height: 6000 };
          setWidth(dim.width);
          setHeight(dim.height);
          analyzeSpan(baseKey, dim);
        }}
      >
        <option value="" disabled>
          Select Slab
        </option>
        {Object.keys(slabData).map((key) => {
          const slabKey = `${key}-${parseInt(key) + 1}${String.fromCharCode(
            key.charCodeAt(1) + 1
          )}`;
          return (
            <option key={slabKey} value={slabKey}>
              {slabKey}
            </option>
          );
        })}
      </select>
      <label>Width (L_x, mm):</label>
      <input
        type="number"
        value={width}
        onChange={(e) => setWidth(+e.target.value)}
      />
      <label>Height (L_y, mm):</label>
      <input
        type="number"
        value={height}
        onChange={(e) => setHeight(+e.target.value)}
      />
      <button onClick={handleSubmit}>Calculate Load</button>
      <p>Load: {load} kN</p>
      <p>Span Type: {spanType}</p>
      {spanType === "Two-Way" && (
        <div>
          <p>Continuity: {continuity}</p>
          {load > 0 && (
            <div>
              <p>
                Moment (M_x):{" "}
                {calculateTwoWayMoments(
                  width / 1000,
                  height / 1000
                ).m_x.toFixed(2)}{" "}
                kNm
              </p>
              <p>
                Moment (M_y):{" "}
                {calculateTwoWayMoments(
                  width / 1000,
                  height / 1000
                ).m_y.toFixed(2)}{" "}
                kNm
              </p>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default DesignSlabs;
