<template>
    <div class="container my-4 p-3 border rounded bg-light">
        <h4>Filtrar noticias</h4>
        <form @submit.prevent="applyFilters" class="row g-3">
            <!-- Filtro de autor. -->
            <div class="col-md-4">
                <label for="author" class="form-label">Autor</label>
                <input type="text" id="author" v-model="author" class="form-control" placeholder="Nombre del autor" />
            </div>

            <!-- Filtro de fecha desde. -->
            <div class="col-md-4">
                <label for="publishedFrom" class="form-label">Fecha desde</label>
                <input type="date" id="publishedFrom" v-model="publishedFrom" class="form-control" />
            </div>

            <!-- Filtro de fecha hasta. -->
            <div class="col-md-4">
                <label for="publishedTo" class="form-label">Fecha hasta</label>
                <input type="date" id="publishedTo" v-model="publishedTo" class="form-control" />
            </div>

            <!-- Botón para aplicar filtros. -->
            <div class="col-12 text-end">
                <button type="submit" class="btn btn-primary mt-3">Aplicar filtros</button>
            </div>
        </form>
    </div>
</template>

<script>
import { useNewsStore } from '@/stores/NewsStore';
import { ref } from 'vue';

export default {
    setup() {
        // Almacenamiento del store.
        const store = useNewsStore();
        // Variables para los filtros reactivas, que almacenan su valor con cada cambio.
        const author = ref('');
        const publishedFrom = ref('');
        const publishedTo = ref('');

        // Aplicar los filtros al presionar el botón.
        const applyFilters = () => {
            store.setFilters({
                author: author.value,
                publishedFrom: publishedFrom.value,
                publishedTo: publishedTo.value
            });
        };

        // Retornar las variables para que puedan ser usadas en el template.
        return { author, publishedFrom, publishedTo, applyFilters };
    }
};
</script>

<style scoped>
h4 {
    color: #333;
}
</style>