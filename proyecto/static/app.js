document.getElementById("btnCargar").addEventListener("click", () => {
    fetch("/equipos")
        .then(res => res.json())
        .then(data => {
            document.getElementById("resultado").textContent =
                JSON.stringify(data, null, 2);
        });
});