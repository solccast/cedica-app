<script setup>
import { RouterLink, RouterView } from 'vue-router';
import Footer from './components/Footer.vue';
</script>

<template>
  <div class="app">
    <!-- Header Section (Menú de Navegación) -->
    <header class="header bg-dark text-white py-3">
      <div class="container">
        <nav class="navbar navbar-expand-lg navbar-dark">
          <!-- Logo a la izquierda -->
          <RouterLink to="/" class="navbar-brand">CEDICA</RouterLink>

          <!-- Toggler para pantallas pequeñas -->
          <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav"
            aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
          </button>

          <!-- Enlaces de navegación -->
          <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav ms-auto">
              <li class="nav-item">
                <RouterLink to="/information" class="nav-link">Información</RouterLink>
              </li>
              <li class="nav-item">
                <RouterLink to="/task" class="nav-link">Actividades</RouterLink>
              </li>
              <li class="nav-item">
                <RouterLink to="/contact" class="nav-link">Contacto</RouterLink>
              </li>
              <li class="nav-item">
                <RouterLink to="/news" class="nav-link">Noticias</RouterLink>
              </li>
            </ul>
          </div>
        </nav>
      </div>
    </header>

    <!-- Main Content Section (Vista específica) -->
    <main class="container mt-4 flex-grow-1">
      <RouterView />
    </main>

    <!-- Usamos el componente Footer -->
    <Footer />
  </div>
</template>

<style scoped>
/* Estilos adicionales */
.app {
  font-family: 'Arial', sans-serif;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  /* Asegura que la altura sea al menos el 100% de la ventana */
}

.header {
  border-bottom: 2px solid #e3e3e3;
}

.navbar-brand {
  font-size: 1.5rem;
  font-weight: bold;
}

.navbar-nav .nav-link {
  font-size: 1.1rem;
  margin-right: 15px;
}

.navbar-nav .nav-link:hover {
  text-decoration: underline;
}

/* Espaciado del contenido */
.container {
  max-width: 1200px;
}

.navbar-toggler {
  border: none;
}

/* Permite que el main crezca para ocupar el espacio disponible */
.main-content {
  flex-grow: 1;
}
</style>
