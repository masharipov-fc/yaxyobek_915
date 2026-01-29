// Form submit hodisasini boshqarish
document.getElementById('contact-form').addEventListener('submit', function (e) {
    e.preventDefault();
    alert('Xabar yuborildi! Tez orada javob beraman.');
    this.reset();
});

// Navbar scroll animatsiyasi
window.addEventListener('scroll', function () {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.backgroundColor = '#0f0f1a';
    } else {
        navbar.style.backgroundColor = '#1a1a2e';
    }
});