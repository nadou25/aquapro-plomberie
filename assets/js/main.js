/* AquaPro - JS principal partage par toutes les pages */
(function () {
  'use strict';

  // ============== Dark theme only ==============
  document.documentElement.setAttribute('data-theme', 'dark');
  try { localStorage.setItem('aquapro-theme', 'dark'); } catch (e) {}
  document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
    btn.style.display = 'none';
  });

  // ============== Compact header on scroll ==============
  const siteHeader = document.querySelector('.site-header');
  const updateHeader = () => {
    if (siteHeader) siteHeader.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  updateHeader();
  window.addEventListener('scroll', updateHeader, { passive: true });

  // ============== Mobile nav ==============
  const navToggle = document.querySelector('[data-nav-toggle]');
  const mobileNav = document.querySelector('[data-mobile-nav]');
  if (navToggle && mobileNav) {
    navToggle.addEventListener('click', () => {
      const isOpen = mobileNav.classList.toggle('is-open');
      navToggle.classList.toggle('is-open', isOpen);
      navToggle.setAttribute('aria-expanded', String(isOpen));
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });
    mobileNav.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', () => {
        mobileNav.classList.remove('is-open');
        navToggle.classList.remove('is-open');
        navToggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
  }

  // ============== FAQ accordion ==============
  document.querySelectorAll('[data-faq-item]').forEach((item) => {
    const btn = item.querySelector('[data-faq-question]');
    if (!btn) return;
    btn.addEventListener('click', () => {
      const open = item.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', String(open));
    });
  });

  // ============== Hero video fade-in (no poster flash) ==============
  const heroVideo = document.getElementById('hero-video');
  if (heroVideo) {
    const showVideo = () => heroVideo.classList.add('is-ready');
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const compactViewport = window.matchMedia('(max-width: 620px)').matches;
    const saveData = Boolean(navigator.connection && navigator.connection.saveData);

    if (!reduceMotion && !compactViewport && !saveData) {
      heroVideo.play().catch(showVideo);
      if (heroVideo.readyState >= 3) showVideo();
      else {
        heroVideo.addEventListener('canplay', showVideo, { once: true });
        heroVideo.addEventListener('playing', showVideo, { once: true });
      }
    } else {
      showVideo();
    }
  }

  // ============== Reveal on scroll ==============
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add('is-visible');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });
    document.querySelectorAll('[data-reveal]').forEach((el) => io.observe(el));
  }

  // ============== Form contact / booking ==============
  document.querySelectorAll('[data-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const status = form.querySelector('[data-form-status]');
      const submitBtn = form.querySelector('[type=submit]');
      if (submitBtn) { submitBtn.disabled = true; submitBtn.textContent = 'Envoi en cours\u2026'; }
      setTimeout(() => {
        if (status) {
          status.textContent = 'Merci ! Votre demande est bien recue. Un plombier vous rappelle sous 30 min.';
          status.className = 'alert';
        }
        form.reset();
        if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = 'Envoyer la demande'; }
      }, 900);
    });
  });

  // ============== Smooth anchor links ==============
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    const id = a.getAttribute('href');
    if (id.length <= 1) return;
    a.addEventListener('click', (e) => {
      const target = document.querySelector(id);
      if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    });
  });

  // ============== Year stamp ==============
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });
})();
