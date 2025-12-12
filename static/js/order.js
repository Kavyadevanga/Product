// Load products when category changes
function initializeCategoryListener() {
  const categorySelect = document.getElementById("category");
  if (categorySelect) {
    categorySelect.addEventListener("change", loadProductsByCategory);
  }
}

// Load products by category via AJAX
function loadProductsByCategory() {
  const categoryId = this.value;
  const url = categoryId
    ? `/get-products/?category_id=${categoryId}`
    : "/get-products/";

  console.log("Fetching from:", url, "Category ID:", categoryId);

  fetch(url)
    .then((response) => {
      console.log("Response status:", response.status);
      if (!response.ok) {
        return response.text().then((text) => {
          console.error("Server error:", text);
          throw new Error(`HTTP ${response.status}: ${text}`);
        });
      }
      return response.json();
    })
    .then((products) => {
      console.log("Received products:", products);
      updateProductTable(products);
    })
    .catch((error) => {
      console.error("Error loading products:", error);
      alert("Error: " + error.message);
    });
}

// Update the product table with new products
function updateProductTable(products) {
  const tbody = document.querySelector("tbody");
  const grandTotalRow = tbody.querySelector("tr:last-child");

  // Remove all rows except grand total
  while (tbody.children.length > 1) {
    tbody.removeChild(tbody.children[0]);
  }

  if (products.length === 0) {
    const row = document.createElement("tr");
    row.innerHTML =
      '<td colspan="4" style="text-align: center">No products available</td>';
    tbody.insertBefore(row, grandTotalRow);
  } else {
    // Add product rows
    products.forEach((pro) => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${pro.name}</td>
        <td>$${pro.rate}</td>
        <td><input type="number" value="0" min="0" class="quantity" data-product-id="${pro.id}" data-rate="${pro.rate}" name="product_${pro.id}"></td>
        <td>$0.00</td>
      `;
      tbody.insertBefore(row, grandTotalRow);

      // Add event listener to new quantity input
      row.querySelector(".quantity").addEventListener("change", handleQuantityChange);
    });
  }

  // Reset grand total
  updateGrandTotal();
}

// Handle quantity change for individual items
function handleQuantityChange() {
  const rate = parseFloat(this.dataset.rate);
  const quantity = parseFloat(this.value) || 0;
  const total = (rate * quantity).toFixed(2);
  this.parentElement.nextElementSibling.textContent = "$" + total;
  updateGrandTotal();
}

// Update the grand total
function updateGrandTotal() {
  let grandTotal = 0;
  document.querySelectorAll(".quantity").forEach((input) => {
    const rate = parseFloat(input.dataset.rate);
    const quantity = parseFloat(input.value) || 0;
    grandTotal += rate * quantity;
  });
  const grandTotalCell = document.querySelector("tbody tr:last-child td:last-child");
  if (grandTotalCell) {
    grandTotalCell.textContent = "$" + grandTotal.toFixed(2);
  }
}

// Initialize quantity change listeners for initial products
function initializeQuantityListeners() {
  document.querySelectorAll(".quantity").forEach((input) => {
    input.addEventListener("change", handleQuantityChange);
  });
}

// Handle cancel button
function initializeCancelButton() {
  const cancelBtn = document.querySelector(".btn-cancel");
  if (cancelBtn) {
    cancelBtn.addEventListener("click", function () {
      if (confirm("Are you sure you want to cancel?")) {
        window.history.back();
      }
    });
  }
}

// Initialize all event listeners when DOM is ready
document.addEventListener("DOMContentLoaded", function () {
  initializeCategoryListener();
  initializeQuantityListeners();
  initializeCancelButton();
});
