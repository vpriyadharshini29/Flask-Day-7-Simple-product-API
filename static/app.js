const API_URL = "/api/products";

document.addEventListener("DOMContentLoaded", () => {
  const productTableBody = document.querySelector("#productTable tbody");
  const productForm = document.querySelector("#productForm");

  // Load products
  async function loadProducts() {
    const res = await fetch(API_URL);
    const products = await res.json();
    productTableBody.innerHTML = "";
    products.forEach(p => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${p.id}</td>
        <td>${p.name}</td>
        <td>${p.price}</td>
        <td>${p.in_stock}</td>
        <td class="text-end">
          <button class="btn btn-sm btn-danger" onclick="deleteProduct(${p.id})">Delete</button>
        </td>
      `;
      productTableBody.appendChild(row);
    });
  }

  // Add product
  productForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = document.querySelector("#name").value;
    const price = document.querySelector("#price").value;
    const in_stock = document.querySelector("#in_stock").value;

    await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ name, price, in_stock })
    });

    productForm.reset();
    loadProducts();
  });

  // Delete product
  window.deleteProduct = async (id) => {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    loadProducts();
  };

  loadProducts();
});
