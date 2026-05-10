// ============================================================
// main.js – BusPass Cloud Frontend Scripts
// ============================================================

// ── Auto-dismiss alerts after 5 seconds ──────────────────
document.addEventListener('DOMContentLoaded', () => {
  const alerts = document.querySelectorAll('.alert.alert-dismissible');
  alerts.forEach(alert => {
    setTimeout(() => {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      bsAlert.close();
    }, 5000);
  });

  // ── Animate stat numbers on scroll ─────────────────────
  animateCounters();
});

/**
 * Animates .stat-number elements from 0 to their final value
 * when they enter the viewport.
 */
function animateCounters() {
  const counters = document.querySelectorAll('.stat-number');
  if (!counters.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const el  = entry.target;
      const raw = el.textContent.trim();
      // Only animate pure numbers
      if (!/^\d+$/.test(raw)) return;
      const end = parseInt(raw, 10);
      let current = 0;
      const step = Math.max(1, Math.ceil(end / 30));
      const timer = setInterval(() => {
        current = Math.min(current + step, end);
        el.textContent = current;
        if (current >= end) clearInterval(timer);
      }, 35);
      observer.unobserve(el);
    });
  }, { threshold: 0.5 });

  counters.forEach(el => observer.observe(el));
}
