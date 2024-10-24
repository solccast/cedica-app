document.getElementById('caballoForm').addEventListener('submit', function(event) {
    const archivo = document.getElementById('archivo').value;
    const urlExterna = document.getElementById('url_externa').value;

    if (!archivo && !urlExterna) {
        event.preventDefault(); // Evitar el envío del formulario
        document.getElementById('errorMensaje').style.display = 'block';
    }
});