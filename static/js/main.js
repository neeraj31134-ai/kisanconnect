document.addEventListener("DOMContentLoaded", function () {
  // Mobile nav toggle
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  var authArea = document.querySelector(".nav-auth");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var isOpen = links.style.display === "flex";
      links.style.display = isOpen ? "none" : "flex";
      links.style.flexDirection = "column";
      links.style.position = "absolute";
      links.style.top = "64px";
      links.style.left = "0";
      links.style.right = "0";
      links.style.background = "#F1EEE2";
      links.style.padding = "18px 24px";
      links.style.borderBottom = "1px solid #DAD5C2";
      if (authArea) authArea.style.display = isOpen ? "flex" : "none";
    });
  }

  // Live order total on the product detail page
  var qtyInput = document.getElementById("order-quantity");
  var totalOutput = document.getElementById("order-total-preview");
  if (qtyInput && totalOutput) {
    var unitPrice = parseFloat(qtyInput.dataset.unitPrice || "0");
    var update = function () {
      var qty = parseFloat(qtyInput.value || "0");
      var total = isNaN(qty) ? 0 : qty * unitPrice;
      totalOutput.textContent = "Rs " + total.toLocaleString("en-IN", { maximumFractionDigits: 2 });
    };
    qtyInput.addEventListener("input", update);
    update();
  }

  // Simple FAQ accordion
  document.querySelectorAll(".faq-question").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var answer = btn.nextElementSibling;
      var open = answer.style.display === "block";
      document.querySelectorAll(".faq-answer").forEach(function (a) { a.style.display = "none"; });
      answer.style.display = open ? "none" : "block";
    });
  });
});
