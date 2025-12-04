import React, { useState } from 'react';
import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000/api'

// Document generator for invoices, quotations, and taking off sheets
function DocumentGenerator({ clientId }) {
  const [documentType, setDocumentType] = useState('invoice');
  const [items, setItems] = useState([{ description: '', quantity: 0, unitPrice: 0 }]);

  const addItem = () => {
    setItems([...items, { description: '', quantity: 0, unitPrice: 0 }]);
  };

  const updateItem = (index, field, value) => {
    const newItems = [...items];
    newItems[index][field] = value;
    setItems(newItems);
  };

  const generateDocument = async () => {
    console.log('Genarating Document:',`${API_BASE_URL}/documents/${documentType}`, 'with data:', { clientId, items})
    try {
      const response = await axios.post(`${API_BASE_URL}/documents/${documentType}`, { clientId, items}, {
        responseType: 'blob' //For Downloading PDF
      });
      console.log('Document Genarated succesfully')
      const blob = response.data
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${documentType}-${clientId}.pdf`;
      a.click();
      window.URL.revokeObjectURL(url)
    } catch (err) {
      console.error('Error generating document:', err);
    }
  };

  return (
    <div className="mt-4">
      <h3 className="text-xl font-semibold mb-2">Generate Document</h3>
      <select
        value={documentType}
        onChange={(e) => setDocumentType(e.target.value)}
        className="border rounded p-2 mb-4"
      >
        <option value="invoice">Invoice</option>
        <option value="quotation">Quotation</option>
        <option value="taking-off">Taking Off Sheet</option>
      </select>
      {items.map((item, index) => (
        <div key={index} className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-2">
          <input
            type="text"
            placeholder="Description"
            value={item.description}
            onChange={(e) => updateItem(index, 'description', e.target.value)}
            className="border rounded p-2"
          />
          <input
            type="number"
            placeholder="Quantity"
            value={item.quantity}
            onChange={(e) => updateItem(index, 'quantity', parseFloat(e.target.value))}
            className="border rounded p-2"
          />
          <input
            type="number"
            placeholder="Unit Price"
            value={item.unitPrice}
            onChange={(e) => updateItem(index, 'unitPrice', parseFloat(e.target.value))}
            className="border rounded p-2"
          />
        </div>
      ))}
      <button
        onClick={addItem}
        className="bg-gray-600 text-white px-4 py-2 rounded mr-2"
      >
        Add Item
      </button>
      <button
        onClick={generateDocument}
        className="bg-blue-600 text-white px-4 py-2 rounded"
      >
        Generate {documentType.charAt(0).toUpperCase() + documentType.slice(1)}
      </button>
    </div>
  );
}

export default DocumentGenerator;