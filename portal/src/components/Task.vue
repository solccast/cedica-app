<template>
    <div class="container mt-5 mb-5">
        <!-- Título de la sección. -->
        <h2 class="text-center text-primary mb-4">Actividades que realiza CEDICA</h2>
        <div class="row">
            <div class="col-md-12">
                <!-- Sección de rehabilitación ecuestre. -->
                <div class="activity-card p-4 shadow-lg rounded mb-4">
                    <h4 class="text-secondary">
                        <i class="bi bi-heart text-primary"></i> Rehabilitación ecuestre
                    </h4>
                    <p>
                        La actividad que realizamos se denomina internacionalmente <strong>Rehabilitación
                            Ecuestre</strong>
                        y es una terapia integral que apunta a la recuperación de la persona en sus dimensiones
                        biológica,
                        psíquica y social.
                    </p>
                    <p>
                        La Rehabilitación Ecuestre utiliza al caballo de manera terapéutica, aprovechando las
                        características de su naturaleza innata y de su medio ambiente como facilitadores del proceso
                        rehabilitador.
                    </p>
                </div>
                <!-- Sección de programa de voluntariado. -->
                <div class="activity-card p-4 shadow-lg rounded mb-4">
                    <h4 class="text-secondary">
                        <i class="bi bi-people text-primary"></i> Programa de voluntariado
                    </h4>
                    <p>
                        En el <strong>Programa de Voluntariado</strong> de CEDICA, las personas que desean sumarse a la
                        institución reciben una capacitación durante la cual adquieren el conocimiento necesario para
                        desempeñarse como Operadores de Pista.
                    </p>
                    <p>
                        Los Voluntarios firman un Compromiso de Honor mediante el cual se comprometen a trabajar una
                        tarde
                        por semana durante un año, complementando la tarea del Equipo de CEDICA.
                    </p>
                </div>
                <!-- Sección de becas y financiamiento. -->
                <div class="activity-card p-4 shadow-lg rounded mb-4 last-card">
                    <h4 class="text-secondary">
                        <i class="bi bi-cash-stack text-primary"></i> Becas y financiamiento
                    </h4>
                    <p>
                        Las actividades son totalmente gratuitas para todos los alumnos y alumnas, que son becados
                        gracias a
                        los aportes del Ministerio de Desarrollo Social, el Instituto de Loterías y Casinos de la
                        Provincia
                        de Buenos Aires, el Hipódromo de La Plata y el Campo Arroyo San Juan.
                    </p>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: "Task",
};
</script>

<style scoped>
/* Contenedor de las tarjetas. */
.activity-card {
    background-color: #f9f9f9;
    border-left: 5px solid #007bff;
    border-radius: 8px;
}

/* Título de la sección. */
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

/* Texto de las tarjetas. */
p {
    line-height: 1.6;
    color: #555;
    margin-bottom: 1rem;
}

/* Título de cada tarjeta. */
h4 {
    font-size: 1.3rem;
    font-weight: bold;
    margin-bottom: 1rem;
}

/* Margen inferior para la última tarjeta. */
.last-card {
    margin-bottom: 20px;
}
</style>