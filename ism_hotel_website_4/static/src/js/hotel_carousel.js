/** @odoo-module 

document.addEventListener("DOMContentLoaded", function () {
    console.log("Hotel carousel loaded!");

    const carouselElement = document.querySelector('#hotelCarousel');
    if (carouselElement) {
        new bootstrap.Carousel(carouselElement, {
            interval: 3000,
            wrap: true
        });
    }
});**/
/** @odoo-module **/

document.addEventListener("DOMContentLoaded", function () {
    console.log("Hotel carousels loaded!");

    // select all carousels with class 'carousel'
    const carouselElements = document.querySelectorAll('.carousel.slide');

    carouselElements.forEach(function(carouselElement) {
        new bootstrap.Carousel(carouselElement, {
            interval: 3000,
            wrap: true
        });
    });
});
