function enableCheckboxAsignation() {
  const radioYes = document.getElementById('radio_yes_asignation');

  // Mostrar el div si se selecciona "Sí", ocultarlo si se selecciona "No"
  if (radioYes.checked) {
    div1.style.display = 'block';
  } else {
    div1.style.display = 'none';
  }
}


function toggleTextField() {
  const textField = document.getElementById("observations");
  const numericField = document.getElementById("beca-percentage");
  const radioYes = document.getElementById("radio_yes");

  // Habilita el campo de texto si "Sí" está seleccionado
  textField.disabled = !radioYes.checked;
  numericField.disabled = !radioYes.checked;
}

function toggleSelectField() {
  const selectField = document.getElementById("selectField-diagnostic");
  const selectFieldType = document.getElementById("selectField-disc-type");
  const radioYes = document.getElementById("radioYes");
  const radioNo = document.getElementById("radioNo");

  if (radioYes.checked) {
    // Habilitar los campos
    selectField.disabled = false;
    selectFieldType.disabled = false;
  } else if (radioNo.checked) {
    // Deshabilitar y vaciar los campos
    selectField.disabled = true;
    selectFieldType.disabled = true;
    selectField.value = "";
    selectFieldType.value = "";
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
