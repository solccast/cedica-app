import { defineStore } from 'pinia';
import axios from 'axios';

// Creación y exportación del store para ser usado en los distintos componentes.
export const useNewsStore = defineStore('newsStore', {
  state: () => ({
    // Listado de noticias.
    news: [],
    // Filtros de búsqueda.
    filters: {
      author: '',
      publishedFrom: '',
      publishedTo: ''
    },
    // Datos de paginación.
    pagination: {
      page: 1,
      perPage: 3,
      total: 0
    },
    // Indicador de carga.
    loading: false
  }),

  actions: {
    // Aplica nuevos filtros a la lista de noticias y asegura que la paginación comience en la primera página al cambiar los filtros.
    setFilters(newFilters) {
      // Combina los filtros actuales con los nuevos filtros.
      this.filters = { ...this.filters, ...newFilters };
      // Reinicia la paginación a la primera página para que los nuevos resultados se muestren desde el inicio.
      this.pagination.page = 1;
      // Llama a 'fetchNews()' para obtener los datos de la API usando los nuevos filtros y la página 1.
      this.fetchNews();
    },

    // Cambia la página actual y vuelve a obtener las noticias desde la API, con los filtros aplicados.
    setPage(page) {
      // Actualiza la página actual con el número de página proporcionado.
      this.pagination.page = page;
      // Llama a 'fetchNews()' para obtener los datos de la API para la nueva página.
      this.fetchNews();
    },

    // Obtiene las noticias desde la API con los filtros y paginación.
    async fetchNews() {
      this.loading = true;
      try {
        // Guarda los datos de filtros y paginación en variables.
        const { author, publishedFrom, publishedTo } = this.filters;
        const { page, perPage } = this.pagination;
  
        // Crea los parámetros de consulta.
        const queryParams = new URLSearchParams({
          author: author || undefined,
          published_from: publishedFrom || undefined,
          published_to: publishedTo || undefined,
          page,
          per_page: perPage
        }).toString();
  
        // Realiza la solicitud a la API.
        const response = await axios.get(`https://admin-grupo12.proyecto2024.unlp.edu.ar/api/articles?${queryParams}`);
        const { data, total } = response.data;
  
        // Actualiza el estado con los datos de la API.
        this.news = data;
        this.pagination.total = total;
      } catch (error) {
        console.error("Error al obtener las noticias: ", error);
      } finally {
        this.loading = false;
      }
    }
  },
  getters: {
    // Calcula el total de páginas para mostrarlo en el frontend, lo que hace es redondear el número al próximo entero si el resultado es con coma.
    totalPages(state) {
      return Math.ceil(state.pagination.total / state.pagination.perPage);
    }
  }
});