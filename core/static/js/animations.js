// Scroll animations
const scrollElements = document.querySelectorAll('.fade-in, .slide-in-left, .slide-in-right');

const elementInView = (el, scrollOffset = 0) => {
  const elementTop = el.getBoundingClientRect().top;
  return (
    elementTop <= 
    (window.innerHeight || document.documentElement.clientHeight) * scrollOffset
  );
};

const displayScrollElement = (element) => {
  element.classList.add('appear');
};

const hideScrollElement = (element) => {
  element.classList.remove('appear');
};

const handleScrollAnimation = () => {
  scrollElements.forEach((el) => {
    if (elementInView(el, 0.75)) {
      displayScrollElement(el);
    } else {
      hideScrollElement(el);
    }
  });
};

// Initialize
window.addEventListener('scroll', () => {
  handleScrollAnimation();
});

// Trigger once on load
window.addEventListener('load', () => {
  handleScrollAnimation();
});