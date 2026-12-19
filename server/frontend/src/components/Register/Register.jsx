import React, {useState} from 'react'
export default function Register(){
 const [form,setForm]=useState({username:'',first_name:'',last_name:'',email:'',password:''})
 const [message,setMessage]=useState('')
 const change=e=>setForm({...form,[e.target.name]:e.target.value})
 async function submit(e){e.preventDefault();setMessage('Registering…')
  try{const r=await fetch('/api/auth/register/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(form)});const data=await r.json();setMessage(r.ok?`Account created for ${data.username}`:(data.error||'Registration failed'))}
  catch{setMessage('Could not connect to the Django backend. Start the backend and try again.')}
 }
 return <section className="register"><p className="eyebrow">JOIN OUR COMMUNITY</p><h1>Create your account</h1><form onSubmit={submit}>
 {['username','first_name','last_name','email','password'].map((field)=><label key={field}>{({username:'Username',first_name:'First Name',last_name:'Last Name',email:'Email',password:'Password'})[field]}<input name={field} type={field==='password'?'password':field==='email'?'email':'text'} value={form[field]} onChange={change} required /></label>)}
 <button>Register</button></form><p role="status">{message}</p></section>
}
