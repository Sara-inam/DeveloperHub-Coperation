async function getPrediction() {

    const result = document.getElementById("result");

    result.innerHTML = "Loading Prediction...";

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/predict"
        );

        const data = await response.json();

        result.innerHTML =
            `Predicted Next Day Close Price: $${data.prediction}`;

    } catch (error) {

        result.innerHTML =
            "Error fetching prediction";
    }
}