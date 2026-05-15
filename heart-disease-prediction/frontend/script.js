document.getElementById("predictionForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = {
        age: Number(document.getElementById("age").value),
        sex: Number(document.getElementById("sex").value),
        cp: Number(document.getElementById("cp").value),
        trestbps: Number(document.getElementById("trestbps").value),
        chol: Number(document.getElementById("chol").value),
        fbs: Number(document.getElementById("fbs").value),
        restecg: Number(document.getElementById("restecg").value),
        thalch: Number(document.getElementById("thalch").value),
        exang: Number(document.getElementById("exang").value),
        oldpeak: Number(document.getElementById("oldpeak").value || 0),
        slope: Number(document.getElementById("slope").value),
        ca: Number(document.getElementById("ca").value),
        thal: Number(document.getElementById("thal").value)
    };

    const res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    const result = await res.json();

    // hide form
    document.getElementById("predictionForm").style.display = "none";

    // show result
    document.getElementById("result").innerHTML = `
        <h2>${result.prediction}</h2>
        <p>Risk: ${result.probability}%</p>
    `;

    // show back button
    document.getElementById("backBtn").style.display = "block";
});


// BACK BUTTON LOGIC
document.getElementById("backBtn").addEventListener("click", () => {

    // show form again
    document.getElementById("predictionForm").style.display = "grid";

    // clear result
    document.getElementById("result").innerHTML = "";

    // hide back button
    document.getElementById("backBtn").style.display = "none";
});