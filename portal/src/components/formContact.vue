<script setup>
import { ref, onMounted} from 'vue'
import { validateContact } from '@/validations/validateForm.js'
import { sendMessage } from '@/helper/form.js'
import Modal from '@/components/Modal.vue'

const title = ref('')
const email = ref('')
const message = ref('')
const messageLength = ref(0) 
const maxMessageLength = 500

const showModal = ref(false)
const modalMessage = ref('')
const modalTitle = ref('')

const recaptchaToken = ref('')

const isSubmitting = ref(false)


const onCaptchaCompleted = (response) => {
    recaptchaToken.value = response;
};

const updateMessageLength = () => {
    messageLength.value = message.value.length
}

const resetForm = () => {
    window.grecaptcha.reset()
    recaptchaToken.value = ''
    title.value = ''
    email.value = ''
    message.value = ''
    messageLength.value = 0
}

const submitForm = async () => {
    isSubmitting.value = true;

    if (!recaptchaToken.value) {
        modalMessage.value = 'Por favor, completa el captcha.'
        modalTitle.value = 'Error de CAPTCHA'
        showModal.value = true
        return
    }


    const form = {
        email: email.value,
        title: title.value,
        description: message.value,
        recaptcha: recaptchaToken.value
    }
    
    if (validateContact(form)){
        //Lamado a la API
        try{
            await sendMessage(form);
            modalMessage.value = 'Tu consulta ha sido enviada correctamente. Nos pondremos en contacto a la brevedad.';
            modalTitle.value = '¡Consulta enviada!';
            resetForm();
        } catch (error) {
            if (error.code == "ERR_NETWORK"){
                modalMessage.value = 'Hubo un error al enviar tu consulta. Por favor, intenta nuevamente.'
                modalTitle.value = 'Error al enviar la consulta' 
            } else{
                if (error.response.status == 401) {
                    modalMessage.value = 'Hubo un error con los campos ingresados. Verifica que esten completos e intenta nuevamente'
                    modalTitle.value = 'Error en los campos a completar'

                } else if (error.response.status == 400){
                    modalMessage.value = 'Hubo un error al evaluar el captcha. Por favor, intenta nuevamente.'
                    modalTitle.value = 'Reintenta el reCAPTCHA'
                } else {
                    modalMessage.value = 'Hubo un error al enviar tu consulta. Por favor, intenta nuevamente.'
                    modalTitle.value = 'Error al enviar la consulta'
                } 
            }
        }
    } else{
        modalMessage.value = 'Por favor, corrobora que todos los campos estén completos.'
        modalTitle.value = 'Hubo un error'
    }
    
    showModal.value = true // Muestra el modal
    isSubmitting.value = false;
}

onMounted(() => {
    if (window.grecaptcha) {
        window.grecaptcha.ready(() => {
            window.grecaptcha.render('recaptcha', {
                sitekey: (import.meta.env.VITE_SITE_KEY),
                callback: onCaptchaCompleted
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

            <button type="submit"  class="btn btn-dark" :disabled="isSubmitting">Enviar</button>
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
