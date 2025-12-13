function generate() {
    const name = document.getElementById("input").value;

    fetch("/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name: name })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("output").innerText = data.message;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}
