async function loadLatest() {

    try {

        const response = await fetch("http://127.0.0.1:8000/latest");

        const data = await response.json();

        console.log(data);

        document.getElementById("type").textContent =
            data.type || "-";

        document.getElementById("time").textContent =
            data.time || "-";

        document.getElementById("details").textContent =
            JSON.stringify(data.details, null, 4);

        document.getElementById("description").textContent =
            data.ai.description || "-";

    }

    catch (err) {

        console.log(err);

    }

}

loadLatest();

setInterval(loadLatest, 2000);