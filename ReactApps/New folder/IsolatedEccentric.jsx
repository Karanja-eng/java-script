import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const FoundationFields = [
  { name: "Gk", label: " dead_loads (m)" },
  { name: "Qk", label: " imposed_loads (m)" },
  { name: "f_yk", label: "Steel fy (N/mm²)" },
  { name: "f_ck", label: "Concrete fcu (N/mm²)" },
  { name: "safe_bearing_pressure", label: "Safe Bearing Pressure " },
  { name: "cover", label: "cover (mm)" },
  { name: "bar_dia", label: "Bar Diameter (mm)" },
  { name: "column_size", label: "Column Size(mm)" },
];

const FoundationOutputLabels = {
  bar_diameter: "Bar Diameter",
  bar_spacing: "Bar Spacing",
  area_used: "Area Used",
  area_provided: "Area Provided",
  base_width: "Base Width (mm)",
  eccentricity: "Eccentricity (mm)",
  punching_shear_check: "PUnching Shear Check",
  vertical_shear_check: "Vertical Shear Check",
};

export default function ContileverBeamPage() {
  const [formData, setFormData] = useState({});
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post(
      "http://127.0.0.1:8001/beam/isolated_pad_eccentric",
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
            fields={FoundationFields}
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
        <DynamicOutput data={result} labels={FoundationOutputLabels} />
      </div>
      <div className="">
        <BeamHistoryPage />
      </div>
    </div>
  );
}
