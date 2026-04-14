const navToggle = document.querySelector(".nav-toggle");
const navLinks = document.querySelector(".nav-links");

if (navToggle && navLinks) {
  navToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });
}

const reveals = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.14 }
  );
  reveals.forEach(item => observer.observe(item));
} else {
  reveals.forEach(item => item.classList.add("visible"));
}

document.querySelectorAll("[data-filter]").forEach(button => {
  button.addEventListener("click", () => {
    const filter = button.dataset.filter;
    document.querySelectorAll("[data-filter]").forEach(item => item.classList.remove("active"));
    button.classList.add("active");

    document.querySelectorAll("[data-category]").forEach(card => {
      const show = filter === "all" || card.dataset.category === filter;
      card.style.display = show ? "" : "none";
    });
  });
});

document.querySelectorAll(".profile-tab").forEach(tab => {
  tab.addEventListener("click", () => {
    const target = tab.dataset.target;
    document.querySelectorAll(".profile-tab").forEach(item => item.classList.remove("active"));
    document.querySelectorAll(".profile-content").forEach(item => item.classList.remove("active"));
    tab.classList.add("active");
    document.getElementById(target)?.classList.add("active");
  });
});

document.querySelectorAll("[data-form]").forEach(form => {
  form.addEventListener("submit", event => {
    event.preventDefault();
    const notice = form.querySelector(".notice") || document.querySelector(`#${form.dataset.notice}`);
    if (notice) {
      notice.classList.add("show");
      notice.textContent = "Thanks. Your FutureAI inquiry is ready for the admissions team.";
    }
    form.reset();
  });
});

const year = document.querySelector("[data-year]");
if (year) {
  year.textContent = new Date().getFullYear();
}
