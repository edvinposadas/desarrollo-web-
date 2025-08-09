const API_URL = "http://127.0.0.1:5000/api/retos";

async function obtenerRetos() {
    const res = await fetch(API_URL);
    const retos = await res.json();
    mostrarRetos(retos);
}

function mostrarRetos(retos) {
    const tablero = document.getElementById("tablero");
    tablero.innerHTML = "";
    retos.forEach(r => {
        const div = document.createElement("div");
        div.classList.add("card");
        div.innerHTML = `<h3>${r.titulo}</h3>
                         <p>${r.descripcion}</p>
                         <p>Categoría: ${r.categoria}</p>
                         <p>Dificultad: ${r.dificultad}</p>
                         <p>Estado: ${r.estado}</p>
                         <button onclick="eliminarReto(${r.id})">Eliminar</button>`;
        tablero.appendChild(div);
    });
}

async function crearReto() {
    const data = {
        titulo: document.getElementById("titulo").value,
        descripcion: document.getElementById("descripcion").value,
        categoria: document.getElementById("categoria").value,
        dificultad: document.getElementById("dificultad").value,
        estado: document.getElementById("estado").value
    };
    await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });
    obtenerRetos();
}

async function eliminarReto(id) {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    obtenerRetos();
}

obtenerRetos();
