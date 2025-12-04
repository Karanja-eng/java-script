import React, { useState } from "react";
import axios from "axios";
import DynamicForm from "../Functionalities/DynamicForm";
import DynamicOutput from "../Functionalities/DynamicOutput";
import BeamHistoryPage from "../Functionalities/DynamicTable";

const beamFields = [
  { name: "spans", label: "beam Span (m)" },
  { name: "fy", label: "Steel fy (N/mm²)" },
  { name: "fcu", label: "Concrete fcu (N/mm²)" },
  { name: "imposed_load", label: "Concrete Cover (mm)" },
  { name: "dead_load", label: " Compression steel (mm)" },
  { name: "exposure_class", label: "Tension Steel (mm)" },
];

const beamOutputLabels = {
  ultimate_loads_kN_m: "Ultimate Load",
  effective_depth_mm: "Effective Depth",
  width_mm: "Width",
  nominal_cover_mm: "Cover",
  design_moments_kNm: "Design Moments",
  reactions_kN: "Reactions",
  max_moments_kNm: "max Moments",
  shear_force_kN: "shear Force",
  shear_stress_N_mm2: "Shear Stress",
  torsional_moment_kNm: "Torsional Moment",
  torsional_shear_stress_N_mm2: "Torsional Shear Stress",
  vc_N_mm2: " Vc",
  Asv_sv_mm2_mm: "Asv",
  As_tens_mm2: "Area Tenion Reainf",
  Diameter_tens_bars_mm: "Diameter Tension Reinf",
  num_tens_bars: "Number Tension Reinf",
  As_comp_mm2: "Area Comp Reinf",
  Diameter_comp_bars_mm: "Diameter Comp Reinf",
  num_comp_bars: "number Comp Reinf",
  deflection_passed: "Deflection Check",
  anchorage_length_mm: "Anchorage Length",
};

export default function CurvedBeamPage() {
  const [formData, setFormData] = useState({});
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post(
      "http://127.0.0.1:8001/beam/design_curved_beam",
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
