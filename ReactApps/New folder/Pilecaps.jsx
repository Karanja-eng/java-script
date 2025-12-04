import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const FoundationFields = [
  { name: "axial_load", label: "Axial Load (KN)" },
  { name: "num_piles", label: "Number Of Piles " },
  { name: "pile_diameter", label: "DiameterOf Piles (mm) " },
  { name: "pile_capacity", label: " Caopacity of Piles (Kn) " },
  { name: "f_yk", label: "Steel fy (N/mm²)" },
  { name: "f_ck", label: "Concrete fcu (N/mm²)" },
  { name: "cover", label: "cover (mm)" },
  { name: "bar_dia", label: "Bar Diameter (mm)" },
];

const FoundationOutputLabels = {
  bar_diameter: "Bar Diameter",
  cap_side: "Pile Cap Side",
  bar_spacing: "Bar Spacing",
  area_used: "Area Used",
  Shear_check: "Shear Check",
  punching_shear_check: "PUnching Shear Check",
  pile_capacity_check: "Pile capacity Check",
  pile_spacing: "Pile Spacing",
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
      "http://127.0.0.1:8001/beam/pile_cap",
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
