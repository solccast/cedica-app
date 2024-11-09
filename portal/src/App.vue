<script setup>
import { RouterLink, RouterView } from 'vue-router';
import Footer from './components/Footer.vue';
</script>

<template>
  <div class="app">

    <!-- Menú de navegación. -->
    <header class="header bg-dark text-white py-3">
      <div class="container">
        <nav class="navbar navbar-expand-lg navbar-dark">

          <!-- Logo de cedica. -->
          <RouterLink to="/" class="navbar-brand">CEDICA</RouterLink>

          <!-- Toggler para menú responsive. -->
          <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav"
            aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
          </button>

          <!-- Enlaces de navegación. -->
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

    <!-- Contenido principal. -->
    <main class="container mt-4 flex-grow-1">
      <RouterView />
    </main>

    <!-- Componente con el footer. -->
    <Footer />
  </div>
</template>

<style scoped>
/* Estilos generales. */
.app {
  font-family: 'Arial', sans-serif;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.header {
  border-bottom: 2px solid #e3e3e3;
}

/* Logo con el nombre de cedica. */
.navbar-brand {
  font-size: 1.5rem;
  font-weight: bold;
}

/* Enlaces del navbar. */
.navbar-nav .nav-link {
  font-size: 1.1rem;
  margin-right: 15px;
}

/* Enlaces del navbar con el mouse por encima. */
.navbar-nav .nav-link:hover {
  text-decoration: underline;
}

/* Contenedor del navbar. */
.container {
  max-width: 1200px;
}

/* Botón para desplegar el navbar. */
.navbar-toggler {
  border: none;
}

.main-content {
  flex-grow: 1;
}
</style>
