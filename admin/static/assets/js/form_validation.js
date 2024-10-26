document.getElementById('caballoForm').addEventListener('submit', function(event) {
    const archivo = document.getElementById('archivo').value;
    const urlExterna = document.getElementById('url_externa').value;

    if (!archivo && !urlExterna) {
        event.preventDefault(); // Evitar el envío del formulario
        document.getElementById('errorMensaje').style.display = 'block';
    }
});

function agregarCampoDocumento() {
    const container = document.getElementById('documentos-container');
    const documentoEntry = document.createElement('div');
    documentoEntry.classList.add('documento-entry');
    documentoEntry.innerHTML = `
        <input type="file" name="archivo" class="form-control mb-2">
        <input type="url" name="url_externa" class="form-control mb-2" placeholder="Enlace externo (opcional)">
        <select name="tipo_documento" class="form-select mb-3">
            <option value="">Seleccionar tipo de documento</option>
            <option value="Ficha General">Ficha General</option>
            <option value="Planificación de Entrenamiento">Planificación de Entrenamiento</option>
            <option value="Informe de Evolución">Informe de Evolución</option>
            <option value="Carga de Imágenes">Carga de Imágenes</option>
            <option value="Registro Veterinario">Registro Veterinario</option>
        </select>
    `;
    console.log('Archivo form_validation.js cargado correctamente');
    container.appendChild(documentoEntry);
}

function eliminarDocumento(idDocumento, idCaballo) {
    if (confirm('¿Estás seguro de que deseas eliminar este documento?')) {
        
        fetch(`/caballos/${idCaballo}/documento/${idDocumento}/eliminar`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'  // 
            }
        })
        .then(response => {
            if (response.ok) {
                // Recargar la página o actualizar el DOM
                return response.text();  // Recibir la respuesta como texto para manejarla
            } else {
                throw new Error('Error al eliminar el documento.');
            }
        })
        .then(data => {
            console.log('Documento eliminado:', data);
            // Recargar la página después de la eliminación exitosa
            location.reload();  // Recargar la página para actualizar la lista de documentos
        })
        .catch(error => {
            console.error('Error:', error);
        });
    }
}

// Asegurarse de que todos los campos de tipo de documento están seleccionados
function validarTipoDocumento() {
    const documentosContainer = document.getElementById("documentos-container");
    const entries = documentosContainer.getElementsByClassName("documento-entry");

    for (const entry of entries) {
        const archivo = entry.querySelector("input[name='archivo']");
        const urlExterna = entry.querySelector("input[name='url_externa']");
        const tipoDocumento = entry.querySelector("select[name='tipo_documento']");

        // Verificar si se ha añadido un archivo o un enlace externo
        if ((archivo && archivo.files.length > 0) || (urlExterna && urlExterna.value.trim() !== "")) {
            // Verificar que el tipo de documento esté seleccionado
            if (!tipoDocumento || tipoDocumento.value.trim() === "") {
                alert("Debe seleccionar un tipo de documento para cada archivo o enlace añadido.");
                return false;
            }
        }
    }
    return true;
}

// Validación completa al enviar el formulario
document.getElementById('caballoForm').onsubmit = function () {
    return validarTipoDocumento();
};

function confirmarEliminacion() {
    return confirm("¿Estás seguro de que deseas eliminar este caballo? Esta acción no se puede deshacer.");
}