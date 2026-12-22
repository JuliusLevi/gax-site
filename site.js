// Booking opens in a window on the page. If Tekmetric hasn't loaded, the link just goes to the booking site.
var SHOP = 'ec07eab3-29d2-4644-bb6d-750f519b4053';
window.tekmetricBooking = { shopId: SHOP, orgId: undefined };
function loadBooking() {
  if (loadBooking.done) return; loadBooking.done = true;
  var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://booking.tekmetric.com/iframe/modal.css'; document.head.appendChild(l);
  var s = document.createElement('script'); s.src = 'https://booking.tekmetric.com/iframe/modal.js'; document.body.appendChild(s);
}
addEventListener('load', function () { setTimeout(loadBooking, 1500); });
document.querySelectorAll('[data-book]').forEach(function (a) {
  a.addEventListener('pointerenter', loadBooking);
  a.addEventListener('click', function (ev) {
    if (typeof window.onShowBooking === 'function') { ev.preventDefault(); window.onShowBooking(SHOP); }
  });
});
// Letter board: real messages from the sign out front.
var b = document.getElementById('board');
if (b && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  var msgs = ['Best place<br>to take a leak!', 'Is your<br>AC ready<br>for summer'], i = 0;
  setInterval(function () { i = (i + 1) % msgs.length; b.innerHTML = msgs[i]; }, 4500);
}
