
import React, { useEffect, useState } from "react";
import DealerDetails from "../DealerDetails/DealerDetails";

function Dashboard({ username }) {
  const [dealers, setDealers] = useState([]);
  const [carMakes, setCarMakes] = useState([]);
  const [state, setState] = useState("");
  const [error, setError] = useState("");
  const [selectedDealer, setSelectedDealer] = useState(null);

  const loadData = async () => {
    try {
      const dealerResponse = await fetch(
        `http://127.0.0.1:8000/api/dealers/${state ? `?state=${encodeURIComponent(state)}` : ""}`
      );

      const makeResponse = await fetch(
        "http://127.0.0.1:8000/api/car-makes/"
      );

      if (!dealerResponse.ok || !makeResponse.ok) {
        throw new Error("Unable to load dealership data.");
      }

      const dealerData = await dealerResponse.json();
      const makeData = await makeResponse.json();

      setDealers(Array.isArray(dealerData) ? dealerData : dealerData.results || []);
      setCarMakes(Array.isArray(makeData) ? makeData : makeData.results || []);
      setError("");
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    loadData();
  }, [state]);

  if (selectedDealer) {
    return (
      <DealerDetails
        dealerId={selectedDealer.id}
        username={username}
        onBack={() => setSelectedDealer(null)}
      />
    );
  }

  return (
    <div style={{ padding: "25px" }}>
      <p>Logged in as: <strong>{username}</strong></p>

      <h1>Cars Dealership Dashboard</h1>

      <h2>Available Car Makes</h2>
      {carMakes.map((make, index) => (
        <span key={make.id || index} style={{ marginRight: "15px" }}>
          {make.make}
        </span>
      ))}

      <h2>Find Dealerships</h2>

      <select value={state} onChange={(e) => setState(e.target.value)}>
        <option value="">All States</option>
        <option value="Kansas">Kansas</option>
        <option value="Texas">Texas</option>
        <option value="California">California</option>
      </select>

      {error && <p>{error}</p>}

      <div style={{ display: "grid", gap: "15px", marginTop: "20px" }}>
        {dealers.map((dealer) => (
          <div key={dealer.id} style={{ border: "1px solid #ccc", padding: "15px" }}>
            <h3>{dealer.name}</h3>
            <p>{dealer.city}, {dealer.state}</p>
            <p>{dealer.address}</p>
            <p>Phone: {dealer.phone}</p>
            <p>Email: {dealer.email}</p>

            <button onClick={() => setSelectedDealer(dealer)}>
              Review Dealer
            </button>
          </div>
        ))}
      </div>

      {dealers.length === 0 && !error && <p>No dealerships found.</p>}
    </div>
  );
}

export default Dashboard;
