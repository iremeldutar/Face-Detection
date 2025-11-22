document.addEventListener('DOMContentLoaded', () => {
    const animationContainer = document.getElementById('animation-background');

    for (let i = 0; i < 50; i++) {
        const circle = document.createElement('div');
        circle.classList.add('circle');
        circle.style.left = Math.random() * 100 + '%';
        circle.style.animationDelay = Math.random() * 5 + 's';
        circle.style.animationDuration = (Math.random() * 5 + 5) + 's';
        animationContainer.appendChild(circle);
    }
});