document.addEventListener('DOMContentLoaded', function() {
    // Add animation classes to elements on page load
    const animatedElements = document.querySelectorAll('.project-card, .hero-section h1, .hero-section p');
    animatedElements.forEach((element, index) => {
        setTimeout(() => {
            element.classList.add('fadeIn');
        }, 100 * index);
    });

    // Initialize popovers and tooltips if Bootstrap is used
    if (typeof bootstrap !== 'undefined') {
        const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
        popoverTriggerList.map(function (popoverTriggerEl) {
            return new bootstrap.Popover(popoverTriggerEl);
        });

        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
});