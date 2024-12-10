function enableCheckboxAsignation() {
  const radioYes = document.getElementById('radio_yes_asignation');

  // Mostrar el div si se selecciona "Sí", ocultarlo si se selecciona "No"
  if (radioYes.checked) {
    div1.style.display = 'block';
  } else {
    div1.style.display = 'none';
  }
}


// Variables globales para guardar los valores anteriores
let previousTextValue = "";
let previousNumericValue = "";

function toggleTextField() {
  const textField = document.getElementById("observations");
  const numericField = document.getElementById("beca-percentage");
  const radioYes = document.getElementById("radio_yes");
  const radioNo = document.getElementById("radioNo");

  if (radioYes.checked) {
    // Habilita los campos cuando "Sí" está seleccionado
    textField.disabled = false;
    numericField.disabled = false;
    textField.value = previousTextValue.diagnostic || textField.value
    numericField.value = previousNumericValue.diagnostic || numericField.value
  }
  if (radioNo.checked) {
    // Guarda los valores actuales y limpia los campos cuando "No" está seleccionado
    previousTextValue = textField.value;
    previousNumericValue = numericField.value;
    textField.disabled = true;
    textField.value = "";  // Limpia el campo de texto
    numericField.disabled = true;
    numericField.value = "";  // Limpia el campo numérico
  }
}

// Inicializar el estado de los campos al cargar la página
document.addEventListener("DOMContentLoaded", function () {
  toggleTextField();  // Llama a la función para asegurar que los campos estén correctamente habilitados o deshabilitados al inicio
});


let previousData = {
  diagnostic: "",
  type: "",
  description: "",
};

function toggleSelectField() {
  const selectField = document.getElementById("selectField-diagnostic");
  const selectFieldType = document.getElementById("selectField-disc-type");
  const descriptionDiagnostic = document.getElementById("description_diagnostic");
  const radioYes = document.getElementById("radioYes");
  const radioNo = document.getElementById("radio_no_d");

  if (radioYes.checked) {
    // Restaurar valores previos
    selectField.disabled = false;
    selectFieldType.disabled = false;

    selectField.value = previousData.diagnostic || "";
    selectFieldType.value = previousData.type || "";
    descriptionDiagnostic.value = previousData.description || "";
    descriptionDiagnostic.disabled = selectField.value !== "Otro";
  }
  if (radioNo.checked) {
    // Guardar valores previos
    selectField.value = previousData.diagnostic || "";
    selectFieldType.value = previousData.type || "";
    descriptionDiagnostic.value = "";

    // Deshabilitar y vaciar los campos
    selectField.disabled = true;
    selectFieldType.disabled = true;
    descriptionDiagnostic.disabled = true;
  
  }
}

function handleDiagnosticChange() {
  const selectField = document.getElementById("selectField-diagnostic");
  const descriptionDiagnostic = document.getElementById("description_diagnostic");
  const radioYes = document.getElementById("radioYes");

  if (radioYes.checked && selectField.value === "Otro") {
    descriptionDiagnostic.disabled = false;
  } else {
    descriptionDiagnostic.disabled = true;
    descriptionDiagnostic.value = ""; // Limpiar el campo si no es "Otro"
  }
}



function enableOtherTextField() {
  const selectFieldElement = document.getElementById("selectField-diagnostic");
  const textField = document.getElementById("description_diagnostic");

  // Habilita el campo de texto si la opción seleccionada es "Otro"
  // Habilita el campo de texto si la opción seleccionada es "Otro"
  if (selectFieldElement.value === "Otro") {
    textField.disabled = false; // Habilitar el campo de texto
  } else {
    textField.disabled = true;   // Deshabilitar el campo de texto
    textField.value = "";        // Limpiar el campo de texto
  }
}
function toggleCheckboxes() {
  const radioYes = document.getElementById('radio_yes_asignation');
  const checkboxes = document.querySelectorAll('#div1 input[type="checkbox"]');

  if (radioYes.checked) {
    // Habilitar los checkboxes si se seleccionó "Sí"
    checkboxes.forEach(checkbox => checkbox.disabled = false);
  } else {
    // Deshabilitar y limpiar los valores de los checkboxes si se selecciona "No"
    checkboxes.forEach(checkbox => {
      checkbox.checked = false;  // Limpiar el checkbox
      checkbox.disabled = true;   // Deshabilitar el checkbox
    });
  }
}

function toggleRadiosForPension() {
  const selectField = document.getElementById("selectFieldPension");
  const radioYes = document.getElementById("radioPensionYes");

  // Habilita el select si "Sí" está seleccionado
  selectField.disabled = !radioYes.checked;
  if (!radioYes.checked) {
    selectField.value = "";
  }
}

document.addEventListener('DOMContentLoaded', function () {
  const provinceSelect = document.getElementById('province2');
  const localitySelect = document.getElementById('locality2');
  const provinceFromSelect = document.getElementById('province1');
  const localityFromSelect = document.getElementById('locality1');

  // Ejecutar filterLocalities al cargar la página
  filterLocalities('province2', 'locality2', localities);
  filterLocalities('province1', 'locality1', localities);

  // localidadSeleccionada se encuentra en mi html definido
  if (localidadSeleccionada) {
      localitySelect.value = localidadSeleccionada; // Seleccionar la localidad actual del J/A
  }
  if (localidadFromSeleccionada) {
    localityFromSelect.value = localidadFromSeleccionada; // Seleccionar la localidad de nacimiento de J/A
}
});

// Función para actualizar localidades basadas en la provincia seleccionada
function filterLocalities(provinceSelectId, localitySelectId, localities) {
  const provinceSelect = document.getElementById(provinceSelectId);
  const localitySelect = document.getElementById(localitySelectId);
  const selectedProvince = provinceSelect.value;

  // Limpiar las opciones previas
  localitySelect.innerHTML = '<option value="">Selecciona una localidad</option>';

  // Agregar las localidades correspondientes
  if (selectedProvince && localities[selectedProvince]) {
      localities[selectedProvince].forEach(locality => {
          const option = document.createElement('option');
          option.value = locality;
          option.textContent = locality;
          localitySelect.appendChild(option);
      });
  }
}
