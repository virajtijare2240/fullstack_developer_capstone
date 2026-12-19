
import React, { useEffect, useState } from "react";

function DealerDetails({ dealerId, username, onBack }) {
  const [dealer, setDealer] = useState(null);
  const [reviews, setReviews] = useState([]);
  const [reviewText, setReviewText] = useState("");
  const [message, setMessage] = useState("");

  const loadData = async () => {
    try {
      const dealerResponse = await fetch(
        `http://127.0.0.1:8000/api/dealers/${dealerId}/`
      );

      const reviewResponse = await fetch(
        `http://127.0.0.1:8000/api/dealers/${dealerId}/reviews/`
      );

      if (!dealerResponse.ok || !reviewResponse.ok) {
        throw new Error("Unable to load dealer details.");
      }

      setDealer(await dealerResponse.json());
      setReviews(await reviewResponse.json());
    } catch (error) {
      setMessage(error.message);
    }
  };

  useEffect(() => {
    loadData();
  }, [dealerId]);

  const submitReview = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/api/dealers/${dealerId}/reviews/`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            name: username,
            review: reviewText
          })
        }
      );

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(JSON.stringify(errorData));
      }

      setMessage("Review posted successfully!");
      setReviewText("");
      await loadData();
    } catch (error) {
      setMessage("Review submission failed: " + error.message);
    }
  };

  if (!dealer) {
    return <p>{message || "Loading dealer details..."}</p>;
  }

  return (
    <div style={{ padding: "25px" }}>
      <button onClick={onBack}>Back to Dealers</button>

      <h1>{dealer.name}</h1>
      <p>{dealer.city}, {dealer.state}</p>
      <p>{dealer.address}</p>
      <p>Phone: {dealer.phone}</p>
      <p>Email: {dealer.email}</p>

      <h2>Dealer Reviews</h2>

      {reviews.map((item) => (
        <div key={item.id} style={{ border: "1px solid #ccc", padding: "12px", marginBottom: "10px" }}>
          <strong>{item.name}</strong>
          <p>{item.review}</p>
        </div>
      ))}

      {reviews.length === 0 && <p>No reviews yet.</p>}

      <h2>Post a Review</h2>

      <form onSubmit={submitReview}>
        <textarea
          value={reviewText}
          onChange={(e) => setReviewText(e.target.value)}
          placeholder="Write your review"
          required
        />

        <br /><br />

        <button type="submit">Submit Review</button>
      </form>

      <p>{message}</p>
    </div>
  );
}

export default DealerDetails;
