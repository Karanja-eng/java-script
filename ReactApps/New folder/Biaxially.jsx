import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const ColumnFields = [
  { name: "width", label: "Column Width (m)" },
  { name: "depth", label: "Column depth (m)" },
  { name: "f_y", label: "Steel fy (N/mm²)" },
  { name: "f_c", label: "Concrete fcu (N/mm²)" },
  { name: "cover", label: "beam cover (mm)" },
  { name: "bar_dia", label: "bar Diameter (mm)" },
  { name: "link_dia", label: "link Diameter (mm)" },
  { name: "axial_load", label: "Axial Load" },
  { name: "Mx", label: "Mx" },
  { name: "My", label: "My" },
  { name: "clear_height", label: "clear height" },
  { name: "braced", label: "Braced (Bool)" },
  { name: "end_condition_top", label: "End Condition Top" },
  { name: "end_condition_bottom", label: "End Condition Bottom" },
];

const columnOutputFields = {
  A_s: "Aea Steel",
  Bar_diameter: "Bar Diameter (mm)",
  Number_bars: "Number bars",
  link_spacing: "Link spacing (mm)",
  link_dia: "Link Diameter (mm)",
  slender: "Slender",
  design_chart: "Design Chart",
};

export default function BiaxiallyLoadedPage() {
  const [formData, setFormData] = useState({});
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post(
      "http://127.0.0.1:8001/beam/biaxially_loaded_Design",
      Object.fromEntries(
        Object.entries(formData).map(([k, v]) => [k, parseFloat(v)])
      )
    );
    setResult(res.data);
    console.log("data recieved ", res.data);
  };

  return (
    <div className="min-h-screen bg-gray-100 flex w-full   justify-start flex-row gap-5   p-2">
      <div className="overflow-y-auto h-96 ">
        <form
          className="bg-white p-2 rounded-xl shadow-md  w-72    "
          onSubmit={handleSubmit}
        >
          <h2 className="text-2xl font-bold mb-4 text-center">Beam Design</h2>
          <DynamicForm
            fields={ColumnFields}
            formData={formData}
            onChange={handleChange}
          />
          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Design Beam
          </button>
        </form>
      </div>
      <div className="">
        <DynamicOutput data={result} labels={columnOutputFields} />
      </div>
      <div className="">
        <BeamHistoryPage />
      </div>
    </div>
  );
}
