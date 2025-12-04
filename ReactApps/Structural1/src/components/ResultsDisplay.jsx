import React from "react";

function ResultsDisplay({
  beamResults,
  columnResults,
  slabClassifications,
  columnClassifications,
}) {
  return (
    <div className="results-container">
      <h3>Design Results</h3>
      {beamResults && (
        <div>
          <h4>Beam Design</h4>
          <p>
            <strong>Beam Type:</strong>{" "}
            {beamResults.type === "row"
              ? `B${beamResults.index + 1}`
              : `C${beamResults.index + 1}`}
          </p>
          <p>
            <strong>Length:</strong> {beamResults.length.toFixed(2)} m
          </p>
          <p>
            <strong>Uniform Load:</strong> {beamResults.load.toFixed(2)} kN/m
          </p>
          <p>
            <strong>Total Load:</strong> {beamResults.totalLoad.toFixed(2)} kN
          </p>
        </div>
      )}
      {columnResults && (
        <div>
          <h4>Column Loads</h4>
          {columnResults.map((col, idx) => (
            <p key={idx}>
              <strong>
                Column ({col.row},{col.col}):
              </strong>{" "}
              {col.load.toFixed(2)} kN,
              {columnClassifications &&
                columnClassifications[`(${col.row},${col.col})`] && (
                  <span>
                    {" "}
                    Type: {columnClassifications[`(${col.row},${col.col})`]}
                  </span>
                )}
            </p>
          ))}
        </div>
      )}
      {slabClassifications && (
        <div>
          <h4>Slab Classifications</h4>
          {Object.entries(slabClassifications).map(([key, type]) => (
            <p key={key}>
              <strong>Slab {key}:</strong> {type}
            </p>
          ))}
        </div>
      )}
    </div>
  );
}

export default ResultsDisplay;
