<template>
    <nav>
        <ul class="pagination justify-content-center">
            <!-- Botón de página anterior. -->
            <li class="page-item" :class="{ disabled: currentPage === 1 }">
                <button class="page-link" @click="goToPage(currentPage - 1)" :disabled="currentPage === 1">
                    &laquo;
                </button>
            </li>

            <!-- Páginas numeradas. -->
            <li class="page-item" v-for="page in totalPages" :key="page" :class="{ active: currentPage === page }">
                <button class="page-link" @click="goToPage(page)">
                    {{ page }}
                </button>
            </li>

            <!-- Botón de página siguiente. -->
            <li class="page-item" :class="{ disabled: currentPage === totalPages }">
                <button class="page-link" @click="goToPage(currentPage + 1)" :disabled="currentPage === totalPages">
                    &raquo;
                </button>
            </li>
        </ul>
    </nav>
</template>

<script>
import { computed } from 'vue';

export default {
    // Estos datos se esperan recibir desde el componente o vista que lo invoca.
    props: {
        totalItems: {
            type: Number,
            required: true,
        },
        itemsPerPage: {
            type: Number,
            required: true,
        },
        currentPage: {
            type: Number,
            required: true,
        },
    },
    // Cálculo para saber el total de páginas.
    computed: {
        totalPages() {
            return Math.ceil(this.totalItems / this.itemsPerPage);
        },
    },
    // Ir a una página específica, lo que hace es enviar el nuevo número de página al componente que lo invocó.
    methods: {
        goToPage(page) {
            if (page >= 1 && page <= this.totalPages) {
                this.$emit('page-changed', page);
            }
        },
    },
};
</script>

<style scoped>
.page-item.disabled .page-link {
    pointer-events: none;
    color: #ccc;
}

.page-item.active .page-link {
    background-color: #007bff;
    border-color: #007bff;
    color: white;
}
</style>