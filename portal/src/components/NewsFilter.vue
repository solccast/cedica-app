<template>
    <div class="container my-4 p-3 border rounded bg-light">
        <h4>Filtrar noticias</h4>
        <form @submit.prevent="applyFilters" class="row g-3">
            <!-- Filtro de autor. -->
            <div class="col-md-4">
                <label for="author" class="form-label">Autor</label>
                <input type="text" id="author" v-model="author" class="form-control" placeholder="Nombre del autor" />
                <div v-if="errors.author" class="text-danger small">{{ errors.author }}</div>
            </div>

            <!-- Filtro de fecha desde. -->
            <div class="col-md-4">
                <label for="publishedFrom" class="form-label">Fecha desde</label>
                <input type="date" id="publishedFrom" v-model="publishedFrom" class="form-control" />
                <div v-if="errors.publishedFrom" class="text-danger small">{{ errors.publishedFrom }}</div>
            </div>

            <!-- Filtro de fecha hasta. -->
            <div class="col-md-4">
                <label for="publishedTo" class="form-label">Fecha hasta</label>
                <input type="date" id="publishedTo" v-model="publishedTo" class="form-control" />
                <div v-if="errors.publishedTo" class="text-danger small">{{ errors.publishedTo }}</div>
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

        // Variables reactivas para los filtros.
        const author = ref('');
        const publishedFrom = ref('');
        const publishedTo = ref('');

        // Variable para almacenar los errores de validación.
        const errors = ref({
            author: '',
            publishedFrom: '',
            publishedTo: ''
        });

        // Función para validar las fechas.
        const validateDate = (date, field) => {
            if (date && isNaN(Date.parse(date))) {
                errors.value[field] = 'Formato de fecha inválido.';
                return false;
            }
            errors.value[field] = '';
            return true;
        };

        // Función para validar el autor (solo letras y espacios).
        const validateAuthor = () => {
            const authorRegex = /^[a-zA-Z\s]+$/;
            if (author.value && !authorRegex.test(author.value)) {
                errors.value.author = 'El autor solo puede contener letras y espacios.';
                return false;
            }
            errors.value.author = '';
            return true;
        };

        // Función para aplicar los filtros.
        const applyFilters = () => {
            // Limpiar los errores previos.
            errors.value = { author: '', publishedFrom: '', publishedTo: '' };

            // Validar autor.
            let valid = true;
            if (author.value && !validateAuthor()) {
                valid = false;
            }

            // Validación para "Fecha desde".
            if (publishedFrom.value && !validateDate(publishedFrom.value, 'publishedFrom')) {
                valid = false;
            }

            // Validación para "Fecha hasta".
            if (publishedTo.value && !validateDate(publishedTo.value, 'publishedTo')) {
                valid = false;
            }

            // Validar que "Fecha hasta" no sea anterior a "Fecha desde".
            if (publishedFrom.value && publishedTo.value) {
                const fromDate = new Date(publishedFrom.value);
                const toDate = new Date(publishedTo.value);
                if (fromDate > toDate) {
                    errors.value.publishedTo = 'La fecha hasta no puede ser anterior a la fecha desde.';
                    valid = false;
                }
            }

            if (!valid) {
                return; // Detener si hay errores.
            }

            // Si todo es válido, establecer los filtros en el store.
            store.setFilters({
                author: author.value,
                publishedFrom: publishedFrom.value,
                publishedTo: publishedTo.value
            });
        };

        // Retornar las variables para el template.
        return { author, publishedFrom, publishedTo, applyFilters, errors };
    }
};
</script>

<style scoped>
h4 {
    color: #333;
}
</style>