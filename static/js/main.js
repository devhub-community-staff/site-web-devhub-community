// Menu de navigation mobile
(function () {
    const menuToggle = document.getElementById('menuToggle');
    const closeMenu  = document.getElementById('closeMenu');
    const mobileNav  = document.getElementById('mobileNav');
    if (!menuToggle || !closeMenu || !mobileNav) return;

    const navLinks = mobileNav.querySelectorAll('a');

    function openMenu() {
        mobileNav.classList.add('active');
        document.body.classList.add('mobile-menu-active');
        menuToggle.setAttribute('aria-expanded', 'true');
    }

    function closeNavMenu() {
        mobileNav.classList.remove('active');
        document.body.classList.remove('mobile-menu-active');
        menuToggle.setAttribute('aria-expanded', 'false');
    }

    menuToggle.addEventListener('click', openMenu);
    closeMenu.addEventListener('click', closeNavMenu);
    navLinks.forEach(link => link.addEventListener('click', closeNavMenu));

    // Fermeture avec la touche Echap
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && mobileNav.classList.contains('active')) closeNavMenu();
    });
}());

// Copie de l'adresse e-mail du pied de page : clic sur les feuilles = copier,
// clic sur l'adresse = ouvrir le client mail (mailto:). Le bouton n'est JAMAIS
// imbriqué dans le lien, sinon les deux actions se déclencheraient ensemble.
(function () {
    const boutons = document.querySelectorAll('.copy-mail');
    if (!boutons.length) return;

    // Repli hors contexte sécurisé (http) et pour les vieux navigateurs.
    function copierSansClipboard(texte) {
        const zone = document.createElement('textarea');
        zone.value = texte;
        zone.setAttribute('readonly', '');
        zone.style.position = 'fixed';
        zone.style.top = '-1000px';
        zone.style.opacity = '0';
        document.body.appendChild(zone);
        zone.select();
        let ok = false;
        try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
        document.body.removeChild(zone);
        return ok;
    }

    boutons.forEach(function (btn) {
        const labelInitial = btn.getAttribute('aria-label') || '';
        const labelCopie   = btn.getAttribute('data-done') || labelInitial;
        const region       = btn.closest('.footer-mail, .foot');
        let   minuteur     = null;

        btn.addEventListener('click', function () {
            const texte = btn.getAttribute('data-copy') || '';
            const succes = function () {
                btn.classList.add('is-copied');
                btn.setAttribute('aria-label', labelCopie);
                btn.setAttribute('title', labelCopie);
                const status = region && region.querySelector('.sr-status');
                if (status) status.textContent = labelCopie;
                clearTimeout(minuteur);
                minuteur = setTimeout(function () {
                    btn.classList.remove('is-copied');
                    btn.setAttribute('aria-label', labelInitial);
                    btn.setAttribute('title', labelInitial);
                    if (status) status.textContent = '';
                }, 2500);
            };

            if (navigator.clipboard && window.isSecureContext) {
                navigator.clipboard.writeText(texte).then(succes, function () {
                    if (copierSansClipboard(texte)) succes();
                });
            } else if (copierSansClipboard(texte)) {
                succes();
            }
        });
    });
}());
