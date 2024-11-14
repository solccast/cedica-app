<script setup>
import { ref, onMounted} from 'vue'

const title = ref('')
const email = ref('')
const message = ref('')

const submitForm = () => {

    if (title.value && email.value && message.value) {
        console.log('Nombre:', title.value)
        console.log('Correo electrónico:', email.value)
        console.log('Mensaje:', message.value)
        // Aquí envía el formulario y el token al servidor para validación
        alert('Mensaje enviado con éxito')
       
        // Aquí puedes añadir la lógica para enviar el formulario al servidor
    } else {
        alert('Por favor, completa todos los campos.')
    }
}

onMounted(() => {
    if (window.grecaptcha) {
        window.grecaptcha.ready(() => {
            window.grecaptcha.render('recaptcha', {
                sitekey: (import.meta.env.VITE_SITE_KEY),
            })
        })
    } else {
        console.error("reCAPTCHA no se ha cargado correctamente.")
    }
})
</script>

<template>
    <div class=".container">
        <form @submit.prevent="submitForm">
            <div class="form-floating mb-3">
                <input v-model="title" id="name" type="text" required class="form-control" placeholder="Juan Perez Balcedo"/>
                <label for="name">Asunto de la consulta</label>
            </div>
            
            <div class="form-floating mb-3">
                <input v-model="email" id="email" type="email" placeholder="mail@prueba.com" class="form-control"/>
                <label for="email">Dirección de correo electrónico</label>
            </div>
            
            <div class="form-floating mb-3">
                <textarea v-model="message" class="form-control" id="message" rows="10" required maxlength="500" style="height: 100px" minlength="10" placeholder="Dejanos tu consulta :)"></textarea>
                <label for="message">Dejanos tu mensaje </label>
            </div>
            
            <div class="mb-3">
                <div class="g-recaptcha" id="recaptcha">
                    <!--Aqui se mostrará el captcha-->
                </div>
            </div>

            <button type="submit">Enviar</button>
        </form>
    </div>
</template>

<script>
export default {
    name: "FormContact",
};

</script>
