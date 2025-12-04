import React, { useState } from 'react';
import axios from 'axios';
import VATPreviewTable from './VATPreviewTable';

export default function UploadVAT() {
  const [files, setFiles] = useState([]);
  const [data, setData] = useState([]);

  const previewReceipts = async () => {
    const formData = new FormData();
    files.forEach((f) => formData.append("files", f));
    const res = await axios.post("http://localhost:8000/preview_vat/", formData);
    setData(res.data);
  };

  const generateVAT3 = async () => {
    const res = await axios.post("http://localhost:8000/generate_vat/", data, {
      responseType: 'blob'
    });
    const url = window.URL.createObjectURL(new Blob([res.data]));
    const link = document.createElement("a");
    link.href = url;
    link.setAttribute("download", "VAT3_Return.xlsm");
    document.body.appendChild(link);
    link.click();
  };

  const handleRemove = (i) => {
    setData(data.filter((_, index) => index !== i));
  };

  return (
    <div className="p-4 border mt-4">
      <h2 className="text-xl font-semibold">Upload Multiple VAT Receipts</h2>
      <input type="file" multiple onChange={(e) => setFiles([...e.target.files])} />
      <div className="space-x-2 mt-2">
        <button onClick={previewReceipts} className="bg-blue-600 text-white px-4 py-1">Preview</button>
        {data.length > 0 && (
          <button onClick={generateVAT3} className="bg-green-600 text-white px-4 py-1">Download VAT3</button>
        )}
      </div>
      {data.length > 0 && <VATPreviewTable data={data} onDelete={handleRemove} />}
    </div>
  );
}