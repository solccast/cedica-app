function validateEmail(email) {
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailPattern.test(email);
}

function validateTitulo(title) {
    return title.length > 0 && title.length <= 100;
}

function validateDescription(description) {
    return description.length > 0 && description.length <= 500;
}

function validateContact(form) {
    const { email, title, description } = form;
    return validateEmail(email) && validateTitulo(title) && validateDescription(description);
}

export {
    validateContact
}