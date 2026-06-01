import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [products, setProducts] = useState([]), [customers, setCustomers] = useState([]), [orders, setOrders] = useState([]), [stats, setStats] = useState({});
  const [msg, setMsg] = useState('');
  const [product, setProduct] = useState({ name:'', sku:'', price:'', quantity:'' });
  const [customer, setCustomer] = useState({ full_name:'', email:'', phone:'' });
  const [order, setOrder] = useState({ customer_id:'', product_id:'', quantity:'' });

  const request = async (path, options={}) => {
    const res = await fetch(`${API}${path}`, { headers: { 'Content-Type':'application/json' }, ...options });
    if (!res.ok) throw new Error((await res.json()).detail || 'Something went wrong');
    return res.status === 204 ? null : res.json();
  };
  const load = async () => {
    setProducts(await request('/products')); setCustomers(await request('/customers')); setOrders(await request('/orders')); setStats(await request('/dashboard'));
  };
  useEffect(() => { load().catch(e => setMsg(e.message)); }, []);
  const run = async (fn, ok) => { try { await fn(); setMsg(ok); await load(); } catch(e) { setMsg(e.message); } };

  return <div className="app">
    <header><h1>Inventory & Order Management</h1><p>Products, customers, orders and stock tracking</p></header>
    {msg && <div className="alert">{msg}</div>}
    <section className="cards">
      <Card title="Total Products" value={stats.total_products || 0}/><Card title="Total Customers" value={stats.total_customers || 0}/><Card title="Total Orders" value={stats.total_orders || 0}/><Card title="Low Stock" value={stats.low_stock_products || 0}/>
    </section>
    <main className="grid">
      <Panel title="Add Product"><input placeholder="Name" onChange={e=>setProduct({...product,name:e.target.value})}/><input placeholder="SKU" onChange={e=>setProduct({...product,sku:e.target.value})}/><input type="number" placeholder="Price" onChange={e=>setProduct({...product,price:e.target.value})}/><input type="number" placeholder="Quantity" onChange={e=>setProduct({...product,quantity:e.target.value})}/><button onClick={()=>run(()=>request('/products',{method:'POST',body:JSON.stringify({...product,price:Number(product.price),quantity:Number(product.quantity)})}),'Product added')}>Add</button></Panel>
      <Panel title="Add Customer"><input placeholder="Full name" onChange={e=>setCustomer({...customer,full_name:e.target.value})}/><input placeholder="Email" onChange={e=>setCustomer({...customer,email:e.target.value})}/><input placeholder="Phone" onChange={e=>setCustomer({...customer,phone:e.target.value})}/><button onClick={()=>run(()=>request('/customers',{method:'POST',body:JSON.stringify(customer)}),'Customer added')}>Add</button></Panel>
      <Panel title="Create Order"><select onChange={e=>setOrder({...order,customer_id:e.target.value})}><option>Select customer</option>{customers.map(c=><option value={c.id} key={c.id}>{c.full_name}</option>)}</select><select onChange={e=>setOrder({...order,product_id:e.target.value})}><option>Select product</option>{products.map(p=><option value={p.id} key={p.id}>{p.name} - Stock {p.quantity}</option>)}</select><input type="number" placeholder="Quantity" onChange={e=>setOrder({...order,quantity:e.target.value})}/><button onClick={()=>run(()=>request('/orders',{method:'POST',body:JSON.stringify({customer_id:Number(order.customer_id),items:[{product_id:Number(order.product_id),quantity:Number(order.quantity)}]})}),'Order created')}>Create</button></Panel>
    </main>
    <section className="tables"><List title="Products" items={products} del={id=>run(()=>request(`/products/${id}`,{method:'DELETE'}),'Product deleted')} fields={["id","name","sku","price","quantity"]}/><List title="Customers" items={customers} del={id=>run(()=>request(`/customers/${id}`,{method:'DELETE'}),'Customer deleted')} fields={["id","full_name","email","phone"]}/><List title="Orders" items={orders} del={id=>run(()=>request(`/orders/${id}`,{method:'DELETE'}),'Order deleted')} fields={["id","customer_id","total_amount","created_at"]}/></section>
  </div>;
}
function Card({title,value}){return <div className="card"><span>{title}</span><b>{value}</b></div>}
function Panel({title,children}){return <div className="panel"><h2>{title}</h2>{children}</div>}
function List({title,items,fields,del}){return <div className="panel wide"><h2>{title}</h2><div className="table">{items.map(item=><div className="row" key={item.id}>{fields.map(f=><span key={f}><b>{f}:</b> {String(item[f]).slice(0,40)}</span>)}<button className="danger" onClick={()=>del(item.id)}>Delete</button></div>)}</div></div>}
createRoot(document.getElementById('root')).render(<App/>);
