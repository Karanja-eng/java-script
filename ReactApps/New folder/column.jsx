import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";

const columnFields = [
  { name: "Load", label: "Axial Load (Kn)" },
  { name: "Fcu", label: "Concrete Fcu (N/mm²)" },
  { name: "Fy", label: "Steel Fy (N/mm²)" },
  { name: "AreaP", label: " % Area" },
];

const columnOutputsLabels = {
  rebar_count: "Number of Bars ",
  bar_diameter: "Diameter bars (mm)",
  stirrup_diameter: "Diameter Stirrups (mm)",
  spacing: "Spacing Stirrups (mm)",
  height: "Depth Column (mm)",
  width: "Width Column (mm)",
  cover: "Concrete Cover (mm)",
};

export default function Slabpage() {
  const [formData, setFormData] = useState({});
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post(
      "http://127.0.0.1:8000/column_Design",
      Object.fromEntries(
        Object.entries(formData).map(([k, v]) => [k, parseFloat(v)])
      )
    );
    setResult(res.data);
  };

  return (
    <div className="min-h-screen bg-gray-100 flex w-full   justify-start flex-row gap-5   p-2">
      <div className="overflow-y-auto h-96 ">
        <form
          className="bg-white p-2 rounded-xl shadow-md  w-72    "
          onSubmit={handleSubmit}
        >
          <h2 className="text-2xl font-bold mb-4 text-center">Column Design</h2>
          <DynamicForm
            fields={columnFields}
            formData={formData}
            onChange={handleChange}
          />
          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Design Column
          </button>
        </form>
      </div>
      <div className="">
        <DynamicOutput data={result} labels={columnOutputsLabels} />
      </div>
    </div>
  );
}
