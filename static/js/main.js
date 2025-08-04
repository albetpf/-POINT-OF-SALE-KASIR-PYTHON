console.log("Aplikasi Kasir Dimuat.");
document.addEventListener("DOMContentLoaded", function() {
    const sidebarToggler = document.getElementById('sidebar-toggler');
    const togglerIcon = document.getElementById('toggler-icon');

    if (sidebarToggler && togglerIcon) {
        sidebarToggler.addEventListener('click', function() {
            document.body.classList.toggle('sidebar-toggled');
            if (document.body.classList.contains('sidebar-toggled')) {
                togglerIcon.classList.remove('bi-chevron-left');
                togglerIcon.classList.add('bi-chevron-right');
                sidebarToggler.setAttribute('title', 'Tampilkan Sidebar');
            } else {
                togglerIcon.classList.remove('bi-chevron-right');
                togglerIcon.classList.add('bi-chevron-left');
                sidebarToggler.setAttribute('title', 'Sembunyikan Sidebar');
            }
        });
    }
    
    document.querySelectorAll('.product-card').forEach(card => {
        card.addEventListener('click', function(e) {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            const ripple = document.createElement('span');
            ripple.classList.add('ripple');
            ripple.style.left = `${x}px`;
            ripple.style.top = `${y}px`;
            
            this.appendChild(ripple);

            setTimeout(() => {
                ripple.remove();
            }, 600); 
        });
    });

});