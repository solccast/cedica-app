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
  const textField = document.getElementById("description_diagnostic");
  const radioYes = document.getElementById("radioYes");

  // Habilita el select si "Sí" está seleccionado
  selectField.disabled = !radioYes.checked;
  selectFieldType.disabled = !radioYes.checked;
  if (!radioYes.checked) {
    textField.disabled = true;
    textField.value = "";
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

document.addEventListener('DOMContentLoaded', function() {
  const provinceSelect = document.getElementById('province2');
  const localitySelect = document.getElementById('locality2');

  // Cargar localidades iniciales
  filterLocalities('province2', 'locality2', localities);

  // Si hay una localidad asociada a la amazona, seleccionarla
  const localidadSeleccionada = "{{ amazona.localidad_actual }}"; // Asegúrate de que este campo tenga el nombre correcto
  if (localidadSeleccionada) {
      localitySelect.value = localidadSeleccionada; // Seleccionar la localidad por defecto
  }
});

// Cargar las localidades según la provincia seleccionada
function filterLocalities(provinceSelectId, localitySelectId, localities) {
  const provinceSelect = document.getElementById(provinceSelectId);
  const localitySelect = document.getElementById(localitySelectId);
  const selectedProvince = provinceSelect.value;

  // Limpiar el select de localidades
  localitySelect.innerHTML = '<option value="">Selecciona una localidad</option>';

  // Llenar el select de localidades basadas en la provincia seleccionada
  if (selectedProvince && localities[selectedProvince]) {
      localities[selectedProvince].forEach(locality => {
          const option = document.createElement('option');
          option.value = locality;
          option.textContent = locality;
          localitySelect.appendChild(option); // Añadir la opción al select
      });
  }

  // Seleccionar la localidad si coincide con la localidad de la amazona
  if (localidadSeleccionada) {
      localitySelect.value = localidadSeleccionada; // Seleccionar la localidad por defecto
  }
}

 // Función para mostrar la sección y llamar al controlador correspondiente
 async function showSection(sectionId, button, url, amazonId = null) {
  // Ocultar todas las secciones
  document.getElementById('general-info').classList.remove('active');
  document.getElementById('documents-info').classList.remove('active');

  // Quitar clase activa de todos los botones
  document.querySelectorAll('.btn-custom').forEach(btn => {
      btn.classList.remove('active-btn');
  });

  // Activar el botón seleccionado
  button.classList.add('active-btn');

  // Hacer la petición al controlador
  try {
      const response = await fetch(url + (amazonId ? `?amazon_id=${amazonId}` : ''));
      const content = await response.text();
      document.getElementById(sectionId).innerHTML = content;
      document.getElementById(sectionId).classList.add('active');
  } catch (error) {
      console.error('Error al cargar la sección:', error);
  }
}