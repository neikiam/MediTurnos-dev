// ================================================
// MediTurnos - Sistema de Gestión de Turnos Médicos
// JavaScript Principal
// ================================================

// Esperar a que el DOM esté completamente cargado
document.addEventListener('DOMContentLoaded', function() {
    
    // ================================================
    // Inicializar tooltips de Bootstrap
    // ================================================
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // ================================================
    // Auto-cerrar alertas después de 5 segundos
    // ================================================
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // ================================================
    // Confirmación antes de eliminar
    // ================================================
    const deleteButtons = document.querySelectorAll('a[href*="eliminar"], button[data-action="delete"]');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('¿Estás seguro de que deseas eliminar este elemento? Esta acción no se puede deshacer.')) {
                e.preventDefault();
            }
        });
    });
    
    // ================================================
    // Validación de fechas (no permitir fechas pasadas)
    // ================================================
    const dateInputs = document.querySelectorAll('input[type="date"]');
    const today = new Date().toISOString().split('T')[0];
    
    dateInputs.forEach(function(input) {
        // Establecer fecha mínima como hoy
        if (!input.hasAttribute('data-allow-past')) {
            input.setAttribute('min', today);
        }
        
        // Validar al cambiar
        input.addEventListener('change', function() {
            if (!input.hasAttribute('data-allow-past') && input.value < today) {
                alert('No puedes seleccionar una fecha pasada.');
                input.value = today;
            }
        });
    });
    
    // ================================================
    // Búsqueda en tiempo real en tablas
    // ================================================
    const searchInputs = document.querySelectorAll('input[data-table-search]');
    searchInputs.forEach(function(input) {
        const tableId = input.getAttribute('data-table-search');
        const table = document.getElementById(tableId);
        
        if (table) {
            input.addEventListener('keyup', function() {
                const searchTerm = this.value.toLowerCase();
                const rows = table.querySelectorAll('tbody tr');
                
                rows.forEach(function(row) {
                    const text = row.textContent.toLowerCase();
                    if (text.includes(searchTerm)) {
                        row.style.display = '';
                    } else {
                        row.style.display = 'none';
                    }
                });
            });
        }
    });
    
    // ================================================
    // Contador de caracteres para textareas
    // ================================================
    const textareas = document.querySelectorAll('textarea[maxlength]');
    textareas.forEach(function(textarea) {
        const maxLength = textarea.getAttribute('maxlength');
        const counter = document.createElement('small');
        counter.className = 'form-text text-muted';
        counter.textContent = `0 / ${maxLength} caracteres`;
        textarea.parentNode.appendChild(counter);
        
        textarea.addEventListener('input', function() {
            const currentLength = this.value.length;
            counter.textContent = `${currentLength} / ${maxLength} caracteres`;
            
            if (currentLength >= maxLength * 0.9) {
                counter.classList.add('text-warning');
            } else {
                counter.classList.remove('text-warning');
            }
        });
    });
    
    // ================================================
    // Smooth scroll para enlaces internos
    // ================================================
    const smoothScrollLinks = document.querySelectorAll('a[href^="#"]');
    smoothScrollLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            if (targetId !== '#' && targetId !== '') {
                e.preventDefault();
                const targetElement = document.querySelector(targetId);
                if (targetElement) {
                    targetElement.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });
    
    // ================================================
    // Formatear números de teléfono automáticamente
    // ================================================
    const phoneInputs = document.querySelectorAll('input[type="tel"], input[name*="telefono"]');
    phoneInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            // Eliminar todo excepto números
            let value = this.value.replace(/\D/g, '');
            
            // Limitar a 10 dígitos
            if (value.length > 10) {
                value = value.substring(0, 10);
            }
            
            // Formatear como (XXX) XXX-XXXX si tiene suficientes dígitos
            if (value.length >= 6) {
                value = `(${value.substring(0, 3)}) ${value.substring(3, 6)}-${value.substring(6)}`;
            } else if (value.length >= 3) {
                value = `(${value.substring(0, 3)}) ${value.substring(3)}`;
            }
            
            this.value = value;
        });
    });
    
    // ================================================
    // Validación de DNI (7-8 dígitos)
    // ================================================
    const dniInputs = document.querySelectorAll('input[name*="dni"]');
    dniInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            // Solo permitir números
            this.value = this.value.replace(/\D/g, '');
            
            // Limitar a 8 dígitos
            if (this.value.length > 8) {
                this.value = this.value.substring(0, 8);
            }
        });
        
        input.addEventListener('blur', function() {
            if (this.value.length > 0 && this.value.length < 7) {
                alert('El DNI debe tener entre 7 y 8 dígitos.');
                this.focus();
            }
        });
    });
    
    // ================================================
    // Loading state para formularios
    // ================================================
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function() {
            const submitButton = this.querySelector('button[type="submit"]');
            if (submitButton) {
                submitButton.disabled = true;
                const originalText = submitButton.innerHTML;
                submitButton.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span> Procesando...';
                
                // Restaurar después de 5 segundos por si hay error
                setTimeout(function() {
                    submitButton.disabled = false;
                    submitButton.innerHTML = originalText;
                }, 5000);
            }
        });
    });
    
    // ================================================
    // Prevenir doble envío de formularios
    // ================================================
    let formSubmitting = false;
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            if (formSubmitting) {
                e.preventDefault();
                return false;
            }
            formSubmitting = true;
            
            // Reset después de 3 segundos
            setTimeout(function() {
                formSubmitting = false;
            }, 3000);
        });
    });
    
    // ================================================
    // Copiar al portapapeles
    // ================================================
    const copyButtons = document.querySelectorAll('[data-copy]');
    copyButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            const textToCopy = this.getAttribute('data-copy');
            navigator.clipboard.writeText(textToCopy).then(function() {
                alert('Copiado al portapapeles');
            });
        });
    });
    
    // ================================================
    // Animación de entrada para elementos
    // ================================================
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    const animateElements = document.querySelectorAll('.card, .feature-card');
    animateElements.forEach(function(element) {
        observer.observe(element);
    });
    
    // ================================================
    // Reloj en tiempo real (opcional)
    // ================================================
    const clockElements = document.querySelectorAll('[data-clock]');
    if (clockElements.length > 0) {
        function updateClock() {
            const now = new Date();
            const timeString = now.toLocaleTimeString('es-AR', {
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
            clockElements.forEach(function(element) {
                element.textContent = timeString;
            });
        }
        updateClock();
        setInterval(updateClock, 1000);
    }
    
    console.log('MediTurnos JavaScript cargado correctamente ✓');
});

// ================================================
// Funciones globales útiles
// ================================================

// Función para formatear fechas
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('es-AR', options);
}

// Función para validar email
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Función para capitalizar texto
function capitalize(text) {
    return text.charAt(0).toUpperCase() + text.slice(1).toLowerCase();
}