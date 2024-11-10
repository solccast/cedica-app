<template>
    <div class="container my-4">
        <h3 class="mb-4">Noticias</h3>

        <!-- Mostrar mensaje mientras se carga. -->
        <div v-if="loading" class="text-center">
            <div class="spinner-border text-primary" role="status"></div>
            <span class="ms-2">Cargando...</span>
        </div>

        <!-- Mostrar mensaje de error si ocurre algún problema. -->
        <div v-if="error" class="alert alert-danger text-center" role="alert">
            Hubo un error al cargar las noticias. Intenta nuevamente más tarde.
        </div>

        <!-- Mostrar mensaje si no hay noticias. -->
        <div v-if="!loading && !error && news.length === 0" class="alert alert-warning text-center" role="alert">
            No hay noticias disponibles en este momento.
        </div>

        <!-- Mostrar noticias si ya cargaron. -->
        <div v-else>
            <div v-for="(newsItem, index) in news" :key="index"
                class="news-item mb-4 p-4 border rounded shadow-sm bg-light">
                <h5 class="news-title">{{ newsItem.title }}</h5>
                <p class="news-summary">{{ newsItem.summary }}</p>
                <p><small><strong>Publicado:</strong> {{ newsItem.published_at }}</small></p>
                <button @click="showDetails(newsItem)" class="btn btn-primary mt-2">Ver completo</button>

                <!-- Mostrar detalles si está seleccionado. -->
                <div v-if="newsItem.showDetails" class="news-details mt-3">
                    <p><strong>Contenido:</strong> {{ newsItem.content }}</p>
                    <p><strong>Actualizado:</strong> {{ newsItem.updated_at }}</p>
                    <p><strong>Autor:</strong> {{ newsItem.author }}</p>
                    <p><strong>Estado:</strong> {{ newsItem.status }}</p>
                </div>
            </div>

            <!-- Componente de paginación solo si hay noticias. -->
            <NewsPagination v-if="news.length > 0" :total-items="pagination.total" :items-per-page="pagination.perPage"
                :current-page="pagination.page" @page-changed="handlePageChanged" />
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

        // Variables reactivas
        const error = ref(null);

        // Solicita las noticias y la paginación desde el store.
        const news = computed(() => store.news);
        const pagination = computed(() => store.pagination);
        const loading = computed(() => store.loading);

        // Cambia de página cuando el usuario hace click en una nueva página.
        const handlePageChanged = (page) => {
            store.setPage(page);
        };

        // Mostrar los detalles completos de una noticia.
        const showDetails = (newsItem) => {
            newsItem.showDetails = !newsItem.showDetails;
        };

        // Manejo de errores
        const fetchNewsWithErrorHandling = async () => {
            try {
                await store.fetchNews();
            } catch (err) {
                console.error("Error al cargar las noticias", err);
                error.value = true;
            }
        };

        // Llama a la función que obtiene las noticias.
        fetchNewsWithErrorHandling();

        // Retorna los datos para poder usarlos en el template.
        return {
            news,
            pagination,
            loading,
            handlePageChanged,
            showDetails,
            error
        };
    }
};
</script>

<style scoped>
.news-item {
    background-color: #f9f9f9;
    border: 1px solid #ddd;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.news-item:hover {
    transform: scale(1.02);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.news-title {
    font-size: 1.25rem;
    font-weight: bold;
}

.news-summary {
    font-size: 1rem;
    color: #555;
}

.news-details {
    background-color: #f1f1f1;
    padding: 1rem;
    border-radius: 8px;
}

.btn-primary {
    font-size: 1rem;
    padding: 0.5rem 1rem;
}

.spinner-border {
    width: 3rem;
    height: 3rem;
}
</style>