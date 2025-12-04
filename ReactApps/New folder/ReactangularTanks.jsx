import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const ReatainingFields = [
  { name: "height", label: " height (m)" },
  { name: "radius", label: " radius (mm)" },
  { name: "max_crack_width", label: " max_crack_width (m)" },
  { name: "steel_grade", label: "Steel Grade " },
  { name: "wall_thickness", label: "Wall Thickness" },
  { name: "concrete_grade", label: "Concrete Grade" },
  { name: "base_condition", label: "Base Condition" },

];

const RetaingFieldOutputs = {
    circumferential_tension: "Circumferential Tension",
    vertical_moment: "vertical Moment",
    circ_steel_area: "Circumference Stel Area",
    circ_bar_spacing: "Circumference Bar Spacing",
    vert_steel_area: "Vertical Stel Area",
    vert_bar_spacing: "Vertical Bar Spacing",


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
      "http://127.0.0.1:8001/beam/circular_tank",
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
            fields={ReatainingFields}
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
        <DynamicOutput data={result} labels={RetaingFieldOutputs} />
      </div>
      <div className="">
        <BeamHistoryPage />
      </div>
    </div>
  );
}
