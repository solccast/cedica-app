<template>
    <footer class="footer bg-dark text-white py-3">
        <div class="container d-flex justify-content-between align-items-center">
            <!-- Contenedor para las redes sociales. -->
            <div>
                <a href="https://www.instagram.com/cedica.equitacionparatodos/?hl=en" target="_blank"
                    class="social-icon">
                    <i class="bi bi-instagram fs-2"></i>
                </a>
                <a href="https://web.facebook.com/cedica.equitacionparatodos/?locale=es_LA&_rdc=1&_rdr" target="_blank"
                    class="social-icon">
                    <i class="bi bi-facebook fs-2"></i>
                </a>
            </div>
            <!-- Contenedor para derechos reservados. -->
            <div>
                <p class="mb-0">&copy; 2024 CEDICA - Todos los derechos reservados</p>
            </div>
        </div>
    </footer>
</template>

<script>
export default {
    name: 'Footer',
};
</script>

<style scoped>
/* Estilos para el contenedor del footer. */
.footer {
    background-color: #343a40;
    color: white;
    margin-top: auto;
}

/* Íconos de las redes sociales. */
.footer .social-icon {
    margin: 0 10px;
    text-decoration: none;
    color: white;
}

/* Íconos de las redes sociales con el mouse encima. */
.footer .social-icon:hover {
    color: #007bff;
}

/* Eliminación de márgenes a los derechos reservados. */
.footer p {
    margin: 0;
}
</style>
