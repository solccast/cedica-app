<template>
    <div class="home">
        <!-- Contenedor para la imagen principal. -->
        <div class="container-fluid mt-0 mb-0">
            <div class="row justify-content-center align-items-center">
                <div class="col-12 col-md-8 col-lg-6">
                    <img src="@/assets/cedica-home.webp" alt="Bienvenido a CEDICA"
                        class="img-fluid rounded shadow-lg" />
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: "Home",
};
</script>

<style scoped>
/* Contenedor principal. */
.home {
    background-color: #f8f9fa;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding-top: 20px;
    padding-bottom: 20px;
}

/* Contenedor de la imagen. */
.container-fluid {
    background-color: transparent;
    padding-left: 0;
    padding-right: 0;
    margin-bottom: 30px;
}

/* Dimensiones de la magen. */
img {
    max-width: 100%;
    height: auto;
}

/* Sombra de la imagen. */
.shadow-lg {
    box-shadow: 4px 4px 6px rgba(0, 0, 0, 0.1);
}

.rounded {
    border-radius: 10px;
}
</style>
