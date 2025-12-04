import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const FoundationFields = [
  { name: "dead_loads", label: " dead_loads (m)" },
  { name: "imposed_loads", label: " imposed_loads (m)" },
  { name: "f_yk", label: "Steel fy (N/mm²)" },
  { name: "f_ck", label: "Concrete fcu (N/mm²)" },
  { name: "positions", label: " Compression steel (mm)" },
  { name: "safe_bearing_pressure", label: "Safe Bearing Pressure " },
  { name: "cover", label: "cover (mm)" },
  { name: "column_size", label: "Column size (mm)" },
  { name: "bar_dia", label: "Bar Diameter (mm)" },
];

const FoundationOutputLabels = {
  Total_Load: "Total Load",
  Length: "Length",
  Width: "Width",
  Pressure: "bearing Pressure",
  Effective_Depth: "Effective Depth",
  Max_Moment: "Max Moment",
  Max_Shear: "Max Shear",
  Long_Provided: "LongitudinaL Area Provided",
  Long_bar_dia: "Longitudinal Bar Diameter",
  Long_spacing: "Longitudinal Bar Spacing",
  Long_area: "Longitudinal Bar Sacing",
  trans_provided: "Transverse Area Provided",
  trans_bar_dia: "Transverse bar Diameter",
  trans_spacing: "TransVerse Bar Spacing",
  trans_area_used: "Transverse Area Used",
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
      "http://127.0.0.1:8001/beam/combined_strip",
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
