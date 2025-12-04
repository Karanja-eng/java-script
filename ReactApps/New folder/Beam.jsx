import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const beamFields = [
  { name: "Span", label: "beam Span (m)" },
  { name: "Fy", label: "Steel fy (N/mm²)" },
  { name: "Fcu", label: "Concrete fcu (N/mm²)" },
  { name: "cover", label: "Concrete Cover (mm)" },
  { name: "comp", label: " Compression steel (mm)" },
  { name: "tens", label: "Tension Steel (mm)" },
  { name: "Qk", label: "Imposed Qk (KN)" },
  { name: "Gk", label: "Dead Gk (KN)" },
  { name: "link", label: "Diameter Link (mm)" },
  { name: "fyv", label: "Links fyv (N/mm²)" },
  { name: "depth", label: "Concrete depth (mm)" },
  { name: "breadth", label: "Concrete breadth (mm)" },
];

const beamOutputLabels = {
  comp_num_bars: "Number Compression Steel",
  comp_diameter: "Diameter Compression Steel (mm)",
  comp_area: "Area Compression Diameter (mm²) ",
  tens_num_bars: "Number Tension Steel",
  tens_diameter: "Diameter Tension Steel (mm)",
  tens_area: "Area Tension Diameter (mm²) ",
  link_diameter: "Diameter Links (mm)",
  link_spacing: "Spacing Links",
  link_value: "Link Table Value",
};

export default function SimplebePage() {
  const [formData, setFormData] = useState({});
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post(
      "http://127.0.0.1:8001/beam/beam_Design",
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
            fields={beamFields}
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
        <DynamicOutput data={result} labels={beamOutputLabels} />
      </div>
      <div className="">
        <BeamHistoryPage />
      </div>
    </div>
  );
}
