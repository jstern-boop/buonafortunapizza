// Menu page: highlight the category chip for the section in view.
(function () {
  var chips = document.querySelectorAll('.scroller a[href^="#"]');
  if (!chips.length || !('IntersectionObserver' in window)) return;
  var byId = {};
  chips.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
  var current = null;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var chip = byId[en.target.id];
      if (!chip || chip === current) return;
      if (current) current.classList.remove('on');
      chip.classList.add('on');
      current = chip;
      var box = chip.parentNode;
      box.scrollTo({ left: chip.offsetLeft - 24, behavior: 'smooth' });
    });
  }, { rootMargin: '-40% 0px -55% 0px' });
  Object.keys(byId).forEach(function (id) {
    var el = document.getElementById(id);
    if (el) io.observe(el);
  });
})();
