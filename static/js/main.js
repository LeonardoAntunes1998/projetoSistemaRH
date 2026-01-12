// Theme Initialization
document.addEventListener('DOMContentLoaded', function() {
    // Toast notifications
    const toastElements = document.querySelectorAll('.alert');
    toastElements.forEach(element => {
        if (element.classList.contains('alert-dismissible')) {
            setTimeout(() => {
                if (element.textContent.includes('Sucesso') || element.classList.contains('alert-success')) {
                    const bsAlert = new bootstrap.Alert(element);
                    setTimeout(() => bsAlert.close(), 4000);
                }
            }, 300);
        }
    });

    // Smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });

    // Navbar active link
    const navLinks = document.querySelectorAll('.nav-link');
    const currentUrl = window.location.pathname;
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentUrl) {
            link.classList.add('active');
        }
    });

    // Form validation
    const forms = document.querySelectorAll('form[novalidate]');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity() === false) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    // Enhanced table functionality
    const tables = document.querySelectorAll('.table');
    tables.forEach(table => {
        // Add hover effects
        const rows = table.querySelectorAll('tbody tr');
        rows.forEach(row => {
            row.addEventListener('mouseenter', () => {
                row.style.backgroundColor = 'rgba(0, 102, 204, 0.05)';
            });
            row.addEventListener('mouseleave', () => {
                row.style.backgroundColor = 'transparent';
            });
        });
    });

    // Confirm delete actions
    const deleteButtons = document.querySelectorAll('[data-action="delete"]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Tem certeza que deseja excluir este item?')) {
                e.preventDefault();
            }
        });
    });

    // Card animations
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.animation = `slideIn 0.3s ease ${index * 0.05}s`;
    });

    // Modal enhancements
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        modal.addEventListener('show.bs.modal', () => {
            document.body.style.overflow = 'hidden';
        });
        modal.addEventListener('hidden.bs.modal', () => {
            document.body.style.overflow = 'auto';
        });
    });

    // Search input enhancement
    const searchInputs = document.querySelectorAll('input[type="search"], input[name="search"]');
    searchInputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.style.boxShadow = '0 0 0 0.2rem rgba(0, 102, 204, 0.25)';
        });
        input.addEventListener('blur', function() {
            this.parentElement.style.boxShadow = 'none';
        });
    });

    // Pagination enhancements
    const paginationItems = document.querySelectorAll('.pagination .page-item');
    paginationItems.forEach(item => {
        const link = item.querySelector('.page-link');
        if (link && item.classList.contains('active')) {
            link.style.cursor = 'default';
        }
    });

    // Tooltip initialization (if using Bootstrap tooltips)
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl));

    // Popover initialization (if using Bootstrap popovers)
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(popoverTriggerEl => new bootstrap.Popover(popoverTriggerEl));
});

// Utility Functions
function formatDate(date) {
    return new Intl.DateTimeFormat('pt-BR').format(new Date(date));
}

function showNotification(message, type = 'info') {
    const alertHtml = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    const container = document.querySelector('.alert-container') || document.querySelector('main');
    if (container) {
        container.insertAdjacentHTML('beforeend', alertHtml);
        setTimeout(() => {
            container.querySelector('.alert').remove();
        }, 4000);
    }
}

function confirmAction(message = 'Tem certeza que deseja continuar?') {
    return confirm(message);
}

// Export for use in other modules
window.DSS_RH = {
    formatDate,
    showNotification,
    confirmAction
};
