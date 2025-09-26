// Handle what happens when the user submits a form
const handleSubmit = async (e) => {
  e.preventDefault();
  const userText = document.getElementById("userText").value;

  fetch("/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ userText }),
  })
    .then((response) => response.json())
    .then((data) => {
      // Give user the result
      document.getElementById("response").innerText =
        data.prediction == 1
          ? `This is Hate Speech. We are ${Math.round(
              data.confidence * 100
            )}% confident`
          : `This is not Hate Speech. We are ${Math.round(
              data.confidence * 100
            )}% confident`;
    })
    .catch((error) => console.error("Error:", error));
};

// Listen for submits on the form
document.getElementById("nameForm").addEventListener("submit", handleSubmit);
