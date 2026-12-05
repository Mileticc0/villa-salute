document.querySelectorAll('form[data-potvrda]').forEach(function (f) {
  f.addEventListener('submit', function (e) { if (!confirm(f.dataset.potvrda)) e.preventDefault(); });
});
