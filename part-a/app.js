

// Load product information from the JSON file
const productList = document.getElementById("product-list");

async function loadProducts() {
  if (!productList) {
    console.error("Product list container not found.");
    return;
  }

  try {
    const response = await fetch("./products.json");

    if (!response.ok) {
      throw new Error("Could not load products.");
    }

    const products = await response.json();

    productList.innerHTML = "";

    products.forEach(function (product) {
      const card = document.createElement("article");
      card.className = "product-card";

      card.innerHTML = `
        <img src="${product.image}" alt="${product.name}">
        <div class="product-info">
          <h3>${product.name}</h3>
          <p>${product.description}</p>
          <p class="product-meta">${product.size}</p>
          <div class="product-bottom">
            <span class="price">₹${product.price}</span>
            <button class="add-button" type="button">Add to cart</button>
          </div>
        </div>
      `;

      const addButton = card.querySelector(".add-button");

      addButton.addEventListener("click", function () {
        addButton.textContent = "Added!";
        addButton.disabled = true;
      });

      productList.appendChild(card);
    });
  } catch (error) {
    productList.textContent =
      "Products could not be loaded. Please run this page using VS Code Live Server.";
    console.error(error);
  }
}

loadProducts();

// Start a 15-minute offer countdown
let remainingSeconds = 15 * 60;

const countdown = document.getElementById("countdown");

function updateCountdown() {
  const minutes = Math.floor(remainingSeconds / 60);
  const seconds = remainingSeconds % 60;

  countdown.textContent =
    String(minutes).padStart(2, "0") +
    ":" +
    String(seconds).padStart(2, "0");

  if (remainingSeconds > 0) {
    remainingSeconds--;
  } else {
    countdown.textContent = "Offer ended";
  }
}

updateCountdown();
setInterval(updateCountdown, 1000);