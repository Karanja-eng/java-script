import React, { useState } from "react";
import axios from "axios";

function Beampage() {
  const [inputs, setInputs] = useState({
    span: "",
    fy: "",
    fcu: "",
    h: "",
    fyv: "",
    cover: "",
    main: "",
    secondary: "",
    Qk: "",
  });

  const [result, setResult] = useState("");
  const handleChange = (e) => {
    setInputs({ ...inputs, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/one_way_slab_Design",
        {
          Span: parseFloat(inputs.span),
          Fy: parseFloat(inputs.fy),
          Fcu: parseFloat(inputs.fcu),
          h: parseFloat(inputs.h),
          fyv: parseFloat(inputs.fyv),

          cover: parseFloat(inputs.cover),
          main: parseFloat(inputs.main),
          secondary: parseFloat(inputs.secondary),
          link: parseFloat(inputs.link),
          Qk: parseFloat(inputs.Qk),
        }
      );
      setResult(res.data);
    } catch (error) {
      alert("Error: " + error.message);
    }
  };

  return (
    <div className="flex  h-screen">
      <div className="text-center w-75 ">
        <div className="bg-slate-500 h-auto">
          <h2 className="font-mono  mb-2 font-semibold">Beam Design Inputs</h2>
          <form className="flex flex-col " onSubmit={handleSubmit}>
            <label className="font-sans ">
              Span (M):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.span}
                placeholder="Enter span"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Fcu (KN/m):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.fcu}
                placeholder="Enter Fcu"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Fy (KN/m):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.fy}
                placeholder="Enter Fy"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Depth (mm):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.depth}
                placeholder="Enter Depth"
                onChange={handleChange}
                required
              />
            </label>
            <br />

            <label>
              Cover (mm):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.cover}
                placeholder="Enter Cover"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Main Bar (mm):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.main}
                placeholder="Enter Compression Diameter"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Distribution Bar (mm):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.distribution}
                placeholder="Enter Tension Diameter"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Links (mm):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.link}
                placeholder="Enter Links"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Gk (KN):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.Gk}
                placeholder="Enter Gk"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <label>
              Qk (KN):{" "}
              <input
                className="bg-gray-300 "
                type="number"
                value={inputs.Qk}
                placeholder="Enter Qk"
                onChange={handleChange}
                required
              />
            </label>
            <br />
            <button className="bg-slate-400 hover:bg-blue-800" type="submit">
              Calculate
            </button>
          </form>
        </div>
      </div>

      <div className="bg-slate-500 ">
        {result && (
          <>
            <div>
              <p>Diameter: {result.diameter} (mm)</p>
              <p># Bars : {result.num_bars}</p>
              <p>Area_s : {result.area} (mm)</p>
              <p>spacing : {result.side} (mm)</p>
            </div>
          </>
        )}
      </div>
    </div>
  );
}
export default Beampage;
