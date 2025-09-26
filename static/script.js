const display = document.getElementById("display");
const buttons = document.querySelectorAll("button");

let currentInput = "";

buttons.forEach(button => {
  button.addEventListener("click", () => {
    const value = button.textContent;

    if (button.classList.contains("clear")) {
      currentInput = "";
      display.textContent = "0";
    } else if (button.classList.contains("equal")) {
      if (currentInput === "") return;

      fetch("/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ expression: currentInput })
      })
      .then(res => res.json())
      .then(data => {
        display.textContent = data.result;
        currentInput = data.result;
      })
      .catch(() => {
        display.textContent = "Error";
      });
    } else {
      if (value === "." && currentInput.includes(".")) return;
      currentInput += value;
      display.textContent = currentInput;
    }
  });
});
