import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const ReatainingFields = [
  { name: "height", label: " height (m)" },
  { name: "soil_unit_weight", label: " soil_unit_weight (m)" },
  { name: "angle_friction", label: "Angle of Friction" },
  { name: "surcharge", label: "Concrete fcu (N/mm²)" },
  { name: "safe_bearing_capacity", label: " Safe Bearing Capacity" },
  { name: "base_width", label: "Base Width " },
  { name: "counterfort_spacing", label: "Counterfort Spacing (m)" },
  { name: "wall_thickness", label: "Wall Thickness" },
  { name: "concrete_grade", label: "Concrete Grade" },
];

const RetaingFieldOutputs = {
  overturning_safe: "Safe Grom Overturning ?",
  sliding_safe: "Safe From Sliding ?",
  stabilizing_moment: "Stabilizing Moment",
  disturbing_moment: "Disturbing Moment",
  friction_force: "Frictional Force",
  horizontal_force: "Horizontal Force",
  moment: "Moment",
  area_steel: "area Of Steel",
  num_bars: "Number of Bars",
  spacing: "Spaing of Bars",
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
      "http://127.0.0.1:8001/beam/counterfort_retaining_wall",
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
