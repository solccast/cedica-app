<template>
    <div class="container my-4 p-3 border rounded bg-light">
        <h4>Filtrar Noticias</h4>
        <form @submit.prevent="applyFilters" class="row g-3">
            <!-- Filtro de Autor -->
            <div class="col-md-4">
                <label for="author" class="form-label">Autor</label>
                <input type="text" id="author" v-model="author" class="form-control" placeholder="Nombre del autor" />
            </div>

            <!-- Filtro de Fecha Desde -->
            <div class="col-md-4">
                <label for="publishedFrom" class="form-label">Fecha Desde</label>
                <input type="date" id="publishedFrom" v-model="publishedFrom" class="form-control" />
            </div>

            <!-- Filtro de Fecha Hasta -->
            <div class="col-md-4">
                <label for="publishedTo" class="form-label">Fecha Hasta</label>
                <input type="date" id="publishedTo" v-model="publishedTo" class="form-control" />
            </div>

            <!-- Botón Aplicar Filtros -->
            <div class="col-12 text-end">
                <button type="submit" class="btn btn-primary mt-3">Aplicar Filtros</button>
            </div>
        </form>
    </div>
</template>

<!-- <script>
import { useArticlesStore } from '@/stores/articlesStore';
import { ref } from 'vue';

export default {
    setup() {
        const store = useArticlesStore();
        const author = ref('');
        const publishedFrom = ref('');
        const publishedTo = ref('');

        const applyFilters = () => {
            store.setFilters({
                author: author.value,
                publishedFrom: publishedFrom.value,
                publishedTo: publishedTo.value
            });
        };

        return { author, publishedFrom, publishedTo, applyFilters };
    }
};
</script> -->

<style scoped>
/* Opcional: Estilos personalizados adicionales */
h4 {
    color: #333;
}
</style>