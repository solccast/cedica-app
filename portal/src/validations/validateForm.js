function validateEmail(email) {
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailPattern.test(email);
}

function validateAsunto(asunto) {
    return asunto.length > 0 && asunto.length <= 100;
}

function validateMessage(message) {
    return message.length > 0 && message.length <= 500;
}

function validateContact(form) {
    const { email, asunto, message } = form;
    return validateEmail(email) && validateAsunto(asunto) && validateMessage(message);
}

export {
    validateContact
}