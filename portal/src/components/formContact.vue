<script setup>
import { ref, onMounted} from 'vue'
import { validateContact } from '@/validations/validateForm.js'
import Modal from '@/components/Modal.vue'

const title = ref('')
const email = ref('')
const message = ref('')
const messageLength = ref(0) 
const maxMessageLength = 500

const showModal = ref(false)
const modalMessage = ref('')
const modalTitle = ref('')

const updateMessageLength = () => {
    messageLength.value = message.value.length
}

const submitForm = () => {

    const form = {
        email: email.value,
        asunto: title.value,
        message: message.value
    }
    
    if (validateContact(form)){
        modalMessage.value = 'Tu consulta ha sido enviada correctamente. Nos pondremos en contacto a la brevedad.'
        modalTitle.value = '¡Consulta enviada!'
    } else{
        modalMessage.value = 'Por favor, corrobora que todos los campos estén correctamente completados.'
        modalTitle.value = 'Hubo un error'
    }
    
    showModal.value = true // Muestra el modal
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
    <div class="container">
        <form @submit.prevent="submitForm">
            <div class="form-floating mb-3">
                <input v-model="title" id="name" type="text" required class="form-control" placeholder="Consulta sobre un presupuesto" minlength="5" maxlength="100"/>
                <label for="name">Asunto de la consulta*</label>
            </div>
            
            <div class="form-floating mb-3">
                <input v-model="email" id="email" type="email" placeholder="mail@prueba.com" class="form-control"/>
                <label for="email">Dirección de correo electrónico*</label>
            </div>
            
            <div class="form-floating mb-3">
                <textarea v-model="message" @input="updateMessageLength" class="form-control" id="message" rows="10" required maxlength="500" style="height: 100px" minlength="10" placeholder="Dejanos tu consulta :)"></textarea>
                <label for="message">Dejanos tu mensaje* (hasta 500 caracteres)</label>
                
                <div class="character-counter">
                    {{ messageLength }} / {{ maxMessageLength }} 
                </div>
            </div>
            
            <p class=".small">Los campos marcados con * son obligatorios.</p>
            
            <div class="mb-3">
                <div class="g-recaptcha" id="recaptcha">
                    <!--Aqui se mostrará el captcha-->
                </div>
            </div>

            <button type="submit"  class="btn btn-dark">Enviar</button>
        </form>
        <Modal v-if="showModal" :message="modalMessage" :title="modalTitle" @close="showModal = false" />

    </div>
</template>

<style scoped>
.character-counter {
    font-size: 0.9em;
    color: gray;
    text-align: right;
    margin-top: 5px;
}
</style>
