import React, { useState, useEffect } from "react";

function GridCanvas({ gridConfig, onGridUpdate }) {
  const [rows, setRows] = useState(gridConfig.rows);
  const [cols, setCols] = useState(gridConfig.cols);
  const [panels, setPanels] = useState(gridConfig.panels);

  const handleCellClick = (row, col) => {
    const length = prompt(
      "Enter panel length (m):",
      panels[`${row}-${col}`]?.length || ""
    );
    const width = prompt(
      "Enter panel width (m):",
      panels[`${row}-${col}`]?.width || ""
    );
    if (length && width && !isNaN(length) && !isNaN(width)) {
      setPanels({
        ...panels,
        [`${row}-${col}`]: {
          length: parseFloat(length),
          width: parseFloat(width),
        },
      });
    }
  };

  useEffect(() => {
    onGridUpdate(rows, cols, panels);
  }, [rows, cols, panels]);

  const renderGrid = () => {
    const grid = [];
    for (let i = 0; i < rows; i++) {
      const row = [];
      for (let j = 0; j < cols; j++) {
        const panel = panels[`${i}-${j}`];
        const width = panel ? panel.width * 50 : 100;
        const height = panel ? panel.length * 50 : 100;
        row.push(
          <div
            key={`${i}-${j}`}
            className="grid-cell"
            style={{ width: `${width}px`, height: `${height}px` }}
            onClick={() => handleCellClick(i, j)}
          >
            <span>
              {panel ? `${panel.length}m x ${panel.width}m` : `Cell ${i},${j}`}
            </span>
          </div>
        );
      }
      grid.push(
        <div key={i} style={{ display: "flex" }}>
          {row}
        </div>
      );
    }
    return grid;
  };

  return (
    <div className="grid-container">
      <h3>Adjust Grid and Set Panel Dimensions</h3>
      <div>
        <label>Rows:</label>
        <input
          type="number"
          value={rows}
          onChange={(e) => setRows(Math.max(1, parseInt(e.target.value) || 1))}
          min="1"
        />
        <label>Columns:</label>
        <input
          type="number"
          value={cols}
          onChange={(e) => setCols(Math.max(1, parseInt(e.target.value) || 1))}
          min="1"
        />
      </div>
      <div style={{ marginTop: "20px" }}>{renderGrid()}</div>
    </div>
  );
}

export default GridCanvas;
