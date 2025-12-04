import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";

const foundationLabels = [
  { name: "GK", label: "Dead Load(KN)" },
  { name: "fy", label: "Steel fy (N/mm²)" },
  { name: "fcu", label: "Concrete fcu (N/mm²)" },
  { name: "c", label: "Concrete Cover (mm)" },
  { name: "b_D", label: " Steel Diameter(mm)" },
  { name: "B_capacity", label: "Bearing capacity Soil (N/mm²)" },
  { name: "QK", label: "Imposed Qk (KN)" },
  { name: "h", label: "base Depth(mm)" },
  { name: "S_c", label: "Column Side (mm)" },
];

const foundationOutputLabels = {
  Diameter: "Steel Diameter (mm)",
  spacing: "steel Spacing (mm)",
  Area: "Area of Steel (mm²)",
  Base_sde: "side of Base in (m)",
  Column_side: "side of Column (mm)",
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
      "http://127.0.0.1:8000/isolated_pad",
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
          <h2 className="text-2xl font-bold mb-4 text-center">Slab Design</h2>
          <DynamicForm
            fields={foundationLabels}
            formData={formData}
            onChange={handleChange}
          />
          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Design Slab
          </button>
        </form>
      </div>
      <div className="">
        <DynamicOutput data={result} labels={foundationOutputLabels} />
      </div>
    </div>
  );
}
