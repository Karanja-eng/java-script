import React, { useState, useEffect } from "react";
import axios from "axios";

const DesignColumns = () => {
  const [columnData, setColumnData] = useState({});
  const [selectedColumn, setSelectedColumn] = useState("");
  const [width, setWidth] = useState(300);
  const [height, setHeight] = useState(300);
  const [rotation, setRotation] = useState(0);
  const [load, setLoad] = useState(0);
  const [columnType, setColumnType] = useState("");
  const [grid, setGrid] = useState({ rows: 3, cols: 3 }); // Default grid size

  useEffect(() => {
    // Fetch grid data to determine column position
    axios
      .get("http://localhost:8000/grid")
      .then((response) => setGrid(response.data))
      .catch((error) => console.error("Error fetching grid data:", error));

    // Fetch column data
    axios
      .get("http://localhost:8000/column_design")
      .then((response) => {
        setColumnData(response.data);
        if (Object.keys(response.data).length > 0) {
          const firstKey = Object.keys(response.data)[0];
          setSelectedColumn(firstKey);
          setWidth(response.data[firstKey].width);
          setHeight(response.data[firstKey].height);
          setRotation(response.data[firstKey].rotation || 0);
          classifyColumn(firstKey);
        }
      })
      .catch((error) => console.error("Error fetching column data:", error));
  }, []);

  const classifyColumn = (key) => {
    const [row, col] = key.split("");
    const rowNum = parseInt(row);
    const colNum = col.charCodeAt(0) - "A".charCodeAt(0) + 1;
    const isCorner =
      (rowNum === 1 || rowNum === grid.rows) &&
      (colNum === 1 || colNum === grid.cols);
    const isEdge =
      (rowNum === 1 ||
        rowNum === grid.rows ||
        colNum === 1 ||
        colNum === grid.cols) &&
      !isCorner;
    setColumnType(isCorner ? "Corner" : isEdge ? "Edge" : "Interior");
  };

  const handleSubmit = () => {
    const data = { id: selectedColumn, width, height, rotation };
    axios
      .post("http://localhost:8000/column_design", data)
      .then((response) => {
        setLoad(response.data.load);
        classifyColumn(selectedColumn);
      })
      .catch((error) => console.error("Error designing column:", error));
  };

  return (
    <div className="design-page">
      <h3>Design Columns</h3>
      <select
        value={selectedColumn}
        onChange={(e) => {
          setSelectedColumn(e.target.value);
          const dim = columnData[e.target.value] || {
            width: 300,
            height: 300,
            rotation: 0,
          };
          setWidth(dim.width);
          setHeight(dim.height);
          setRotation(dim.rotation);
          classifyColumn(e.target.value);
        }}
      >
        <option value="" disabled>
          Select Column
        </option>
        {Object.keys(columnData).map((key) => (
          <option key={key} value={key}>
            {key}
          </option>
        ))}
      </select>
      <label>Width (mm):</label>
      <input
        type="number"
        value={width}
        onChange={(e) => setWidth(+e.target.value)}
      />
      <label>Height (mm):</label>
      <input
        type="number"
        value={height}
        onChange={(e) => setHeight(+e.target.value)}
      />
      <label>Rotation (degrees):</label>
      <input
        type="number"
        value={rotation}
        onChange={(e) => setRotation(+e.target.value)}
      />
      <button onClick={handleSubmit}>Calculate Load</button>
      <p>Load: {load} kN</p>
      <p>Column Type: {columnType}</p>
    </div>
  );
};

export default DesignColumns;
