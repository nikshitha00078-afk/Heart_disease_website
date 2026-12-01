// Prediction form loading message
const predictionForm = document.querySelector(".prediction-card");

if (predictionForm) {
    predictionForm.addEventListener("submit", function () {

        const button = document.querySelector(".predict-button");

        if (button) {
            button.innerHTML = "Analyzing Heart Health...";
            button.disabled = true;
        }

    });
}


// Page loading animation
window.addEventListener("load", function () {
    document.body.classList.add("page-loaded");
});