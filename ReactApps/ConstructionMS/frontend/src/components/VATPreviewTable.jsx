import React from 'react';

export default function VATPreviewTable({ data, onDelete }) {
  return (
    <table className="w-full border mt-4 text-sm">
      <thead>
        <tr className="bg-gray-200">
          <th>Supplier</th><th>KRA PIN</th><th>Date</th><th>Total</th><th>VAT</th><th>Action</th>
        </tr>
      </thead>
      <tbody>
        {data.map((row, i) => (
          <tr key={i} className="border-b">
            <td>{row.supplier}</td>
            <td>{row.kra_pin}</td>
            <td>{row.date}</td>
            <td>{row.total}</td>
            <td>{row.vat}</td>
            <td><button onClick={() => onDelete(i)} className="text-red-500">Remove</button></td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}