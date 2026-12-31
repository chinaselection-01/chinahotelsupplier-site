(function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('open');
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); });
    });
  }

  var form = document.querySelector('#inquiry-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var data = new FormData(form);
      var lines = [
        'Inquiry for E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.',
        '',
        'Name: ' + (data.get('name') || ''),
        'Company: ' + (data.get('company') || ''),
        'Email: ' + (data.get('email') || ''),
        'WhatsApp / Phone: ' + (data.get('phone') || ''),
        'Product series / model: ' + (data.get('series') || ''),
        'Quantity: ' + (data.get('quantity') || ''),
        'Destination: ' + (data.get('destination') || ''),
        'Customization / message:',
        (data.get('message') || '')
      ];
      var url = 'mailto:totti@chinahotelsupplier.com?subject=' +
        encodeURIComponent('Product Inquiry - ' + (data.get('series') || 'Hotel Supplies')) +
        '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = url;
    });
  }

  // Book preview lightbox
  var lightbox = document.querySelector('#book-lightbox');
  if (lightbox) {
    document.querySelectorAll('[data-book-img]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var img = lightbox.querySelector('img');
        img.src = a.getAttribute('data-book-img');
        lightbox.classList.add('show');
        document.body.style.overflow = 'hidden';
      });
    });
    lightbox.addEventListener('click', function () {
      lightbox.classList.remove('show');
      document.body.style.overflow = '';
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        lightbox.classList.remove('show');
        document.body.style.overflow = '';
      }
    });
  }
})();
