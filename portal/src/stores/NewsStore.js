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
    loading: false,
    // Error.
    error: false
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
      this.error = false;
      try {
        // Destructura los datos de filtros y paginación.
        const { author, publishedFrom, publishedTo } = this.filters;
        const { page, perPage } = this.pagination;

        // Crea un objeto con los parámetros de consulta.
        const queryParamsObj = {
          author: author || null,
          published_from: publishedFrom || null,
          published_to: publishedTo || null,
          page,
          per_page: perPage
        };

        // Filtra los parámetros para eliminar valores null o undefined.
        const filteredParams = Object.fromEntries(
          Object.entries(queryParamsObj).filter(([_, value]) => value != null)
        );

        // Genera la cadena de consulta.
        const queryParams = new URLSearchParams(filteredParams).toString();

        // Realiza la solicitud a la API.
        const response = await axios.get(`${import.meta.env.VITE_URL_API}/api/articles?${queryParams}`);

        // Actualiza el estado con los datos obtenidos.
        this.news = response.data.data;
        this.pagination.total = response.data.total;
        this.pagination.page = response.data.page;
        this.pagination.perPage = response.data.per_page;
      } catch (error) {
        this.error = true;
      } finally {
        this.loading = false;
      }
    }
  },

  getters: {
    // Calcula el total de páginas para mostrarlo en el frontend.
    totalPages(state) {
      return Math.ceil(state.pagination.total / state.pagination.perPage);
    }
  }
});