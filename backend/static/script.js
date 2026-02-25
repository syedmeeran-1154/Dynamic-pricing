alert("JS file loaded successfully! ✅");

fetch("/api/products")
  .then(response => response.json())
  .then(data => {
    const container = document.getElementById("products");

    data.forEach(item => {
      const card = document.createElement("div");
      card.className = "card " + item.demand_level.toLowerCase();

      card.innerHTML = `
        <h3>${item.name}</h3>
        <p>Base Price: ₹${item.base_price}</p>
        <p><b>Current Price: ₹${item.current_price}</b></p>
        <p>Demand: ${item.demand_level}</p>
      `;

      container.appendChild(card);
    });
  })
  .catch(error => {
    alert("Error fetching products ❌");
    console.error(error);
  });
