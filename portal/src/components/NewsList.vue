<template>
    <div class="container my-4">
        <h3 class="mb-4 text-center text-primary">Noticias Destacadas</h3>

        <!-- Mostrar mensaje mientras se carga. -->
        <div v-if="loading" class="text-center">
            <div class="spinner-border text-primary" role="status"></div>
            <span class="ms-2">Cargando...</span>
        </div>

        <!-- Mostrar mensaje de error si ocurre algún problema. -->
        <div v-if="error" class="alert alert-danger text-center" role="alert">
            Hubo un error al cargar las noticias. Intenta nuevamente más tarde.
        </div>

        <!-- Mostrar noticias si no hay error y ya cargaron. -->
        <div v-if="!loading && !error && news.length > 0">
            <div v-for="(newsItem, index) in news" :key="index"
                class="news-item mb-4 p-4 rounded shadow-sm bg-white position-relative">
                <h5 class="news-title text-primary">{{ newsItem.title }}</h5>
                <p class="news-summary">{{ newsItem.summary }}</p>
                
                <!-- Fecha de publicación amigable -->
                <p><small>Publicado el {{ formatDate(newsItem.published_at) }}</small></p>

                <button v-if="!newsItem.showDetails" @click="showDetails(newsItem)"
                    class="btn btn-outline-primary mt-2">
                    Ver completo
                </button>

                <!-- Mostrar detalles si está seleccionado. -->
                <div v-if="newsItem.showDetails" class="news-details mt-3 p-3">
                    <p>{{ newsItem.content }}</p>
                    <!-- Fecha de actualización amigable -->
                    <p><small>Actualizado el {{ formatDate(newsItem.updated_at) }}</small></p>
                    <p>{{ newsItem.author }}</p>
                    <button @click="showDetails(newsItem)" class="btn btn-outline-danger mt-3">
                        Cerrar noticia
                    </button>
                </div>
            </div>

            <!-- Componente de paginación solo si hay noticias. -->
            <NewsPagination v-if="news.length > 0" :total-items="pagination.total" :items-per-page="pagination.perPage"
                :current-page="pagination.page" @page-changed="handlePageChanged" />
        </div>

        <!-- Mostrar mensaje si no hay noticias. -->
        <div v-if="!loading && !error && news.length === 0" class="alert alert-warning text-center" role="alert">
            No hay noticias disponibles en este momento.
        </div>
    </div>
</template>

<script>
import { useNewsStore } from '@/stores/NewsStore';
import { computed, ref } from 'vue';
import NewsPagination from '@/components/NewsPagination.vue';

export default {
    components: {
        NewsPagination
    },
    setup() {
        // Obtiene el store de noticias.
        const store = useNewsStore();

        // Solicita las noticias y la paginación desde el store.
        const news = computed(() => store.news);
        const pagination = computed(() => store.pagination);
        const loading = computed(() => store.loading);
        const error = computed(() => store.error);

        // Cambia de página cuando el usuario hace click en una nueva página.
        const handlePageChanged = (page) => {
            store.setPage(page);
        };

        // Mostrar los detalles completos de una noticia.
        const showDetails = (newsItem) => {
            newsItem.showDetails = !newsItem.showDetails;
        };

        // Función para formatear las fechas de manera amigable.
        const formatDate = (dateString) => {
            const options = { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' };
            const date = new Date(dateString);
            return date.toLocaleString('es-ES', options);
        };

        // Manejo de errores.
        const fetchNews = async () => {
            await store.fetchNews();
        };

        // Llama a la función que obtiene las noticias.
        fetchNews();

        // Retorna los datos para poder usarlos en el template.
        return {
            news,
            pagination,
            loading,
            handlePageChanged,
            showDetails,
            error,
            formatDate
        };
    }
};
</script>

<style scoped>
.container {
    max-width: 900px;
}

.news-item {
    border: 1px solid #ddd;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    position: relative;
}

.news-item:hover {
    transform: scale(1.02);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.news-title {
    font-size: 1.5rem;
    font-weight: bold;
}

.news-summary {
    font-size: 1rem;
    color: #555;
}

.news-details {
    background-color: #f8f9fa;
    border-radius: 8px;
    transition: all 0.3s ease;
    animation: fadeIn 0.5s;
}

@keyframes fadeIn {
    from {
        opacity: 0;
    }

    to {
        opacity: 1;
    }
}

.btn-outline-primary {
    font-size: 0.95rem;
    font-weight: bold;
    transition: all 0.3s;
}

.btn-outline-primary:hover {
    background-color: #0d6efd;
    color: #fff;
}

.btn-outline-danger {
    font-size: 0.9rem;
    font-weight: bold;
    transition: all 0.3s;
}

.btn-outline-danger:hover {
    background-color: #dc3545;
    color: #fff;
}
</style>