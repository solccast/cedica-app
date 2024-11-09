<template>
    <div class="container mt-5">
        <!-- Título de la sección. -->
        <h2 class="text-center text-primary mb-4">Información sobre CEDICA</h2>
        <div class="row">
            <!-- Tarjeta con información principal. -->
            <div class="col-md-12">
                <div class="info-card p-4 shadow-lg rounded mb-4">
                    <p class="lead">
                        <strong>El Centro de Equitación para Personas con Discapacidad y Carenciadas (CEDICA)</strong>
                        es
                        una Asociación Civil sin Fines de Lucro, fundada en 1994 en la ciudad de La Plata, Provincia de
                        Buenos Aires.
                    </p>
                    <p>
                        <i class="bi bi-heart-fill text-primary"></i>
                        La misión de CEDICA es la <strong>INCLUSIÓN SOCIAL</strong>: trabajamos con la finalidad de
                        igualar
                        oportunidades en procura de la reinserción familiar, el logro de la escolaridad, la integración
                        laboral y la mejora integral de la calidad de vida de nuestros alumnos y alumnas.
                    </p>
                    <p>
                        <i class="bi bi-people-fill text-primary"></i>
                        Los alumnos y alumnas del CEDICA son personas con distintos niveles de discapacidad física y/o
                        mental, que pueden presentar patologías asociadas, así como individuos en situaciones de riesgo
                        y
                        vulnerabilidad social.
                    </p>
                    <p>
                        <i class="bi bi-house-door-fill text-primary"></i>
                        CEDICA funciona desde su fundación en instalaciones cedidas por el Hipódromo de La Plata, donde
                        contamos no solo con una pista de actividades ecuestres, oficina y salón de capacitación, sino
                        también con el alojamiento de nuestros caballos.
                    </p>
                    <p>
                        <i class="bi bi-tree-fill text-primary"></i>
                        Además, desde 2008 contamos con una segunda sede: el campo Arroyo San Juan en Arturo Seguí, que
                        nos ha
                        permitido ampliar nuestra capacidad de atención y realizar actividades al aire libre.
                    </p>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: "Information",
};
</script>

<style scoped>
/* Fondo claro para la tarjeta de información. */
.info-card {
    background-color: #f9f9f9;
    border-left: 5px solid #007bff;
    border-radius: 8px;
}

/* Estilo del título. */
h2 {
    font-size: 2rem;
    font-weight: bold;
}

/* Iconos destacados. */
.bi {
    font-size: 1.2rem;
    margin-right: 8px;
    color: #007bff;
}

/* Primera sección de texto de la tarjeta. */
.lead {
    font-size: 1.1rem;
    font-weight: 500;
    color: #333;
}

/* Secciones de texto de la tarjeta. */
p {
    line-height: 1.6;
    color: #555;
    margin-bottom: 1rem;
}
</style>