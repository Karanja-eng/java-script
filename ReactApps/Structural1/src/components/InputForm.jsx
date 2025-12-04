import React, { useState } from "react";

function InputForm({
  buildingType,
  onBuildingTypeChange,
  onSubmit,
  gridConfig,
}) {
  const handleSubmit = (e) => {
    e.preventDefault();
    if (!gridConfig.panels || Object.keys(gridConfig.panels).length === 0) {
      alert("Please set dimensions for at least one panel before calculating.");
      return;
    }
    onSubmit();
  };

  return (
    <div className="form-container">
      <h3>Enter Building Type</h3>
      <form onSubmit={handleSubmit}>
        <div>
          <label>Building Type:</label>
          <select
            value={buildingType}
            onChange={(e) => onBuildingTypeChange(e.target.value)}
          >
            <option value="residential">Residential</option>
            <option value="commercial">Commercial</option>
            <option value="industrial">Industrial</option>
          </select>
        </div>
        <button type="submit">Calculate Design</button>
      </form>
    </div>
  );
}

export default InputForm;
