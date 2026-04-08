const API_URL = 'http://127.0.0.1:8000/api/';

document.addEventListener('DOMContentLoaded', () => {
    const navItems = document.querySelectorAll('.nav li');
    const contentArea = document.getElementById('content-area');

    // Navigation Logic
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            navItems.forEach(n => n.classList.remove('active'));
            item.classList.add('active');
            loadView(item.dataset.view);
        });
    });

    // Load initial view
    loadView('dashboard');

    function loadView(view) {
        contentArea.innerHTML = '<h2>Cargando...</h2>';
        switch(view) {
            case 'dashboard':
                contentArea.innerHTML = `
                    <h1 style="font-family: 'Outfit'; font-size: 3rem; margin-bottom: 1rem;">Bienvenido al Gestor</h1>
                    <p style="color: var(--text-secondary); font-size: 1.2rem;">Selecciona una entidad en el menú lateral para administrar Plataformas, Juegos o Equipos.</p>
                `;
                break;
            case 'plataformas':
                fetchData('plataformas', renderPlataformas);
                break;
            case 'juegos':
                fetchData('juegos', renderJuegos);
                break;
            case 'equipos':
                fetchData('equipos', renderEquipos);
                break;
        }
    }

    async function fetchData(endpoint, renderCallback) {
        try {
            const response = await fetch(`${API_URL}${endpoint}/`);
            if (!response.ok) throw new Error('Network response was not ok');
            const data = await response.json();
            renderCallback(data);
        } catch (error) {
            contentArea.innerHTML = `<div class="card" style="border-color: var(--danger)">
                <h3 style="color: var(--danger)">Error de Conexión</h3>
                <p>No se pudo conectar con el Backend (Django). Asegúrate de que el servidor esté corriendo en localhost:8000 y que CORS esté habilitado.</p>
            </div>`;
        }
    }

    function renderPlataformas(data) {
        let html = `<h1 style="margin-bottom: 2rem;">Gestión de Plataformas</h1>`;
        html += `<div class="grid">`;
        data.forEach(p => {
            html += `
                <div class="card">
                    <h3>${p.nombre}</h3>
                    <p><strong>Marca:</strong> ${p.marca}</p>
                    <p><strong>Código:</strong> ${p.codigo_unico}</p>
                    <button class="btn" onclick="alert('Funcionalidad de Edición pendiente')">Editar</button>
                    <button class="btn btn-danger" onclick="deleteData('plataformas', ${p.id})">Eliminar</button>
                </div>
            `;
        });
        html += `</div>`;
        contentArea.innerHTML = html;
    }

    function renderJuegos(data) {
        let html = `<h1 style="margin-bottom: 2rem;">Juegos Disponibles</h1><div class="grid">`;
        data.forEach(j => {
            html += `
                <div class="card">
                    <h3>${j.nombre}</h3>
                    <p><strong>Desarrollador:</strong> ${j.estudio_desarrollador}</p>
                    <p><strong>Tipo:</strong> ${j.tipo}</p>
                    <p><strong>Existencias:</strong> ${j.existencias}</p>
                </div>
            `;
        });
        html += `</div>`;
        contentArea.innerHTML = html;
    }

    function renderEquipos(data) {
        let html = `<h1 style="margin-bottom: 2rem;">Equipos Registrados</h1><div class="grid">`;
        data.forEach(e => {
            html += `
                <div class="card">
                    <h3>${e.nombre}</h3>
                    <p><strong>Nivel:</strong> ${e.nivel}</p>
                    <p><strong>Horas Jugadas:</strong> ${e.horas_juego}</p>
                </div>
            `;
        });
        html += `</div>`;
        contentArea.innerHTML = html;
    }

    window.deleteData = async function(endpoint, id) {
        if(confirm('¿Estás seguro de eliminar este registro?')) {
            try {
                await fetch(`${API_URL}${endpoint}/${id}/`, { method: 'DELETE' });
                document.querySelector('.nav li.active').click(); // Reload view
            } catch (e) {
                alert("Error al eliminar");
            }
        }
    }
});
