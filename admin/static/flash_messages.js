// Oculta automáticamente los mensajes flash después de 5 segundos.
setTimeout(function() {
    let flashMessages = document.getElementById('flash-messages');
    if (flashMessages) {
        flashMessages.style.transition = 'opacity 1s ease-out';
        flashMessages.style.opacity = '0';
        setTimeout(() => flashMessages.remove(), 1000);
    }
}, 5000);