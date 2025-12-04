import React from "react";

const UniversalOutput = ({ data, title = "Results" }) => {
  if (!data) return null;

  return (
    <div className="bg-white dark:bg-gray-800 rounded-lg shadow-md p-6 space-y-4">
      <h3 className="text-xl font-semibold text-gray-800 dark:text-white border-b border-gray-200 dark:border-gray-700 pb-2">
        {title}
      </h3>
      <div className="space-y-3">
        {Object.entries(data).map(([key, value]) => (
          <div
            key={key}
            className="flex justify-between items-center py-2 border-b border-gray-100 dark:border-gray-700"
          >
            <span className="text-sm font-medium text-gray-600 dark:text-gray-400 capitalize">
              {key.replace(/_/g, " ")}
            </span>
            <span className="text-sm font-semibold text-gray-900 dark:text-white">
              {typeof value === "number" ? value.toFixed(2) : value}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
};

export default UniversalOutput;
