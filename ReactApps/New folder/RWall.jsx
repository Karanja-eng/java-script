import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";

const RWallFields = [
  { name: "Uws", label: "Unit Weight Soil (KNm³)" },
  { name: "fy", label: "Steel fy (N/mm²)" },
  { name: "fcu", label: "Concrete fcu (N/mm²)" },
  { name: "C_wall", label: "Wall Concrete Cover (mm)" },
  { name: "C_base", label: "Base Concrete Cover (mm)" },
  { name: "wall_primary", label: " Wall Primary steel (mm)" },
  { name: "wall_secondary", label: " Wall Secondary steel (mm)" },
  { name: "u", label: "Coefficient of friction " },
  { name: "theta", label: "Angle of friction  (°)" },
  { name: "bw", label: "Wall Breadth   (mm)" },
  { namme: "h", label: "wall height  (mm)" },
  { namme: "hb", label: "Base Height  (mm)" },
  { namme: "bs", label: "Breadth of Soil (mm)" },
  { namme: "bah", label: "Breadth of Toe (mm)" },
  { name: "BearingP", label: "Bearing Pressure Soil (KN/m²)" },
];

const RWallOutputLabels = {
  diameter_top: "Diameter Top Steel",
  spacing_top: "spacing Top Steel",
  area_top: "Area Top Steel",
  diameter_bottom: "Diameter bottom Steel",
  spacing_bottom: "spacing bottom Steel",
  area_bottom: "Area bottom Steel",
  effective_depth: "effective_depth (mm)",
  FOS_Overturning: "",
  FOS_Sliding: "",
  comp: "",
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
      "http://127.0.0.1:8000/wall_Design",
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
          <h2 className="text-2xl font-bold mb-4 text-center">
            Retaining Wall Design
          </h2>
          <DynamicForm
            fields={RWallFields}
            formData={formData}
            onChange={handleChange}
          />
          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Design Wall
          </button>
        </form>
      </div>
      <div className="">
        <DynamicOutput data={result} labels={RWallOutputLabels} />
      </div>
    </div>
  );
}
