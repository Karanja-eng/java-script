import React, {useState, useEffect} from "react";
import axios from 'axios'

const api = axios.create({ baseURL: 'http://localhost:8000' });

const  MainApp = () => {
  const [page, setPage] = useState('products');

  const renderPage = () => {
    switch (page) {
      case 'products': return <Products />;
      case 'inventory': return <Inventory />;
      case 'sales': return <Sales />;
      case 'reports': return <Reports />;
      default: return <Products />;
    }
  };

  return (
    <div>
      <nav className="bg-gray-800 p-4">
        <button onClick={() => setPage('products')} className="text-white mr-4">Products</button>
        <button onClick={() => setPage('inventory')} className="text-white mr-4">Inventory</button>
        <button onClick={() => setPage('sales')} className="text-white mr-4">Sales</button>
        <button onClick={() => setPage('reports')} className="text-white">Reports</button>
      </nav>
      {renderPage()}
    </div>
  );
};

const Products = () => {
  const [products, setProducts] = useState([]);
  const [newProduct, setNewProduct] = useState({ name: '', description: '', price: '', category: '' });

  useEffect(() => {
    api.get('/products').then(response => setProducts(response.data));
  }, []);

  const handleSubmit = () => {
    api.post('/products', { ...newProduct, price: parseFloat(newProduct.price) })
      .then(response => setProducts([...products, response.data]));
  };

  return (
    <div className="mt-4">
      <h1 className="text-2xl">Products</h1>
      <div className="flex space-x-2 mb-4">
        <input className="border p-1" value={newProduct.name} onChange={e => setNewProduct({ ...newProduct, name: e.target.value })} placeholder="Name" />
        <input className="border p-1" value={newProduct.description} onChange={e => setNewProduct({ ...newProduct, description: e.target.value })} placeholder="Description" />
        <input className="border p-1" type="number" value={newProduct.price} onChange={e => setNewProduct({ ...newProduct, price: e.target.value })} placeholder="Price" />
        <input className="border p-1" value={newProduct.category} onChange={e => setNewProduct({ ...newProduct, category: e.target.value })} placeholder="Category" />
        <button onClick={handleSubmit} className="bg-blue-500 text-white p-1">Add</button>
      </div>
      <ul>
        {products.map(p => <li key={p.product_id}>{p.name} - ${p.price}</li>)}
      </ul>
    </div>
  );
};

const Inventory = () => {
  const [inventory, setInventory] = useState([]);

  useEffect(() => {
    api.get('/inventory').then(response => setInventory(response.data));
  }, []);

  const updateQuantity = (product_id, quantity) => {
    api.put(`/inventory/${product_id}`, { quantity })
      .then(response => setInventory(inventory.map(item => item.product_id === product_id ? response.data : item)));
  };

  return (
    <div className="mt-4">
      <h1 className="text-2xl">Inventory</h1>
      <table className="w-full border">
        <thead>
          <tr><th className="border">Product ID</th><th className="border">Quantity</th><th className="border">Action</th></tr>
        </thead>
        <tbody>
          {inventory.map(item => (
            <tr key={item.inventory_id}>
              <td className="border">{item.product_id}</td>
              <td className="border">{item.quantity}</td>
              <td className="border">
                <input type="number" defaultValue={item.quantity} onBlur={e => updateQuantity(item.product_id, parseInt(e.target.value))} className="border p-1" />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

const Sales = () => {
  const [products, setProducts] = useState([]);
  const [saleItems, setSaleItems] = useState([{ product_id: '', quantity: 1 }]);

  useEffect(() => {
    api.get('/products').then(response => setProducts(response.data));
  }, []);

  const addItem = () => setSaleItems([...saleItems, { product_id: '', quantity: 1 }]);
  const handleItemChange = (index, field, value) => {
    const newItems = [...saleItems];
    newItems[index][field] = value;
    setSaleItems(newItems);
  };

  const handleSubmit = () => {
    const details = saleItems.map(item => ({
      product_id: parseInt(item.product_id),
      quantity: parseInt(item.quantity),
      price_at_sale: products.find(p => p.product_id === parseInt(item.product_id))?.price || 0
    }));
    api.post('/sales', { payment_method: 'cash', details })
      .then(() => setSaleItems([{ product_id: '', quantity: 1 }]));
  };

  return (
    <div className="mt-4">
      <h1 className="text-2xl">Record Sale</h1>
      {saleItems.map((item, index) => (
        <div key={index} className="flex space-x-2 mb-2">
          <select className="border p-1" value={item.product_id} onChange={e => handleItemChange(index, 'product_id', e.target.value)}>
            <option value="">Select Product</option>
            {products.map(p => <option key={p.product_id} value={p.product_id}>{p.name}</option>)}
          </select>
          <input className="border p-1" type="number" value={item.quantity} onChange={e => handleItemChange(index, 'quantity', e.target.value)} />
        </div>
      ))}
      <button onClick={addItem} className="bg-green-500 text-white p-1 mr-2">Add Item</button>
      <button onClick={handleSubmit} className="bg-blue-500 text-white p-1">Record Sale</button>
    </div>
  );
};

const Reports = () => {
  const [salesPerProduct, setSalesPerProduct] = useState([]);
  const [totalSales, setTotalSales] = useState(0);

  useEffect(() => {
    api.get('/reports/sales_per_product').then(response => setSalesPerProduct(response.data));
    api.get('/reports/total_sales').then(response => setTotalSales(response.data.total_sales));
  }, []);

  return (
    <div className="mt-4">
      <h1 className="text-2xl">Sales Reports</h1>
      <h2 className="text-xl mt-2">Total Sales: ${totalSales.toFixed(2)}</h2>
      <h2 className="text-xl mt-2">Sales Per Product</h2>
      <table className="w-full border">
        <thead>
          <tr><th className="border">Product ID</th><th className="border">Name</th><th className="border">Quantity</th><th className="border">Total</th></tr>
        </thead>
        <tbody>
          {salesPerProduct.map(item => (
            <tr key={item.product_id}>
              <td className="border">{item.product_id}</td>
              <td className="border">{item.name}</td>
              <td className="border">{item.total_quantity}</td>
              <td className="border">${item.total_sales.toFixed(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default MainApp