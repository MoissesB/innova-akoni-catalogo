(function () {
  "use strict";
  const supported = ["es", "en", "fr"];
  const storageKey = document.currentScript?.dataset.localeKey || "innova-boutique-language";
  const keys = ["innova-boutique-language", storageKey];
  const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
  const requested = new URL(location.href).searchParams.get("lang");
  let locale = [requested, read(storageKey), read("innova-boutique-language"), "es"].find(value => supported.includes(value));
  function remember() { keys.forEach(key => { try { localStorage.setItem(key, locale); } catch {} }); }
  function localiseUrl(value) {
    const url = new URL(value, location.href);
    const allowed = (/^(127\.0\.0\.1|localhost)$/.test(location.hostname) && /^(127\.0\.0\.1|localhost)$/.test(url.hostname)) || url.origin === location.origin
      || url.origin === "https://innova-boutique.com"
      || url.origin === "https://alfred-kerbs-innova-eyewear.moisses.chatgpt.site"
      || (url.origin === "https://thalia-innova.com" && /^\/innova-(akoni|jisco|silhouette)-catalogo\//.test(url.pathname));
    if (!allowed || !/^https?:$/.test(url.protocol) || /\.(?:png|jpe?g|webp|svg|pdf|mp4|zip|css|js)$/i.test(url.pathname)) return url.href;
    url.searchParams.set("lang", locale);
    return url.href;
  }
  const chromeCopy = {"Navegación principal":["Main navigation","Navigation principale"],"Navegación global de Innova Boutique":["Innova Boutique global navigation","Navigation globale Innova Boutique"],"JISCO, inicio":["JISCO home","Accueil JISCO"],"Idioma":["Language","Langue"],"COMPRA PROFESIONAL": ["FOR OPTICAL PROFESSIONALS", "ESPACE PROFESSIONNEL"], "Cómo comprar": ["How to order", "Comment commander"], "Cómo preparar tu selección": ["Put together your selection", "Préparez votre sélection"], "Elige modelos, acabados y cantidades en cualquiera de las cinco marcas. Revisa el pedido global y descarga el PDF para contactar a Innova.": ["Choose models, finishes and quantities from any of the five brands. Review your combined selection, then download the PDF to send your enquiry to Innova.", "Choisissez vos modèles, finitions et quantités parmi les cinq marques. Vérifiez votre sélection, puis téléchargez le PDF pour adresser votre demande à Innova."], "Disponibilidad y condiciones sujetas a confirmación comercial.": ["Availability and commercial terms are subject to confirmation.", "La disponibilité et les conditions commerciales sont à confirmer."], "Ver el proceso de compra →": ["How to place a trade enquiry →", "Comment préparer une demande professionnelle →"], "Ver el proceso de compra": ["How to place a trade enquiry", "Comment préparer une demande professionnelle"], "Cambiar catálogo de marca": ["Switch brand catalogue", "Changer de catalogue de marque"], "MI SELECCIÓN": ["MY SELECTION", "MA SÉLECTION"], "Abrir mi selección": ["Open my selection", "Ouvrir ma sélection"], "Cerrar selección": ["Close selection", "Fermer la sélection"], "Mostrar barra de marcas y selección": ["Show brands and selection bar", "Afficher la barre des marques et de sélection"], "Ocultar barra de marcas y selección": ["Hide brands and selection bar", "Masquer la barre des marques et de sélection"], "Abrir catálogo": ["Open catalogue", "Ouvrir le catalogue"], "Ayuda comercial de Innova Eyewear": ["Innova Eyewear trade enquiries", "Informations professionnelles Innova Eyewear"], "Exclusivo para ópticas": ["For optical professionals only", "Réservé aux professionnels de l’optique"], "Cerrar ayuda": ["Close help", "Fermer l’aide"], "Este catálogo es exclusivo para ópticas y empresas del sector. El mínimo es de 50 piezas en total, de una marca o combinando las cinco. El código especial autorizado permite preparar una cantidad inferior.": ["This catalogue is for optical professionals. The minimum order is 50 pieces in total, from one brand or a mix of the five. An authorised special order code allows a smaller quantity.", "Ce catalogue est réservé aux professionnels de l’optique. Le minimum est de 50 pièces au total, d’une seule marque ou en combinant les cinq. Un code de commande spéciale autorisé permet de préparer une quantité inférieure."], "Después descarga el pedido en PDF. Innova valida la óptica, la disponibilidad, las condiciones comerciales y el transporte antes de confirmar.": ["Then download your selection as a PDF. Innova will review your business details, availability, commercial terms and delivery before confirming.", "Téléchargez ensuite votre sélection au format PDF. Innova vérifiera les coordonnées de votre entreprise, la disponibilité, les conditions commerciales et le transport avant confirmation."], "Explorar el catálogo": ["Explore the catalogue", "Explorer le catalogue"], "Ver selección Balmain →": ["View Balmain selection →", "Voir la sélection Balmain →"]};
  const chromeSources = new WeakMap();
  const chromeAttributeSources = new WeakMap();
  function chromeText(value) {
    const leading = value.match(/^\s*/)?.[0] || "", trailing = value.match(/\s*$/)?.[0] || "";
    const key = value.trim().replace(/\s+/g, " ");
    const target = chromeCopy[key]?.[locale === "en" ? 0 : 1];
    return locale === "es" || !target ? value : leading + target + trailing;
  }
  function chrome() {
    document.querySelectorAll("header, nav, .brand-catalog-dock, .brand-catalog-dock__toggle, .brand-order-close, .brand-loader, .balmain-catalog-dock, .balmain-catalog-dock__toggle, .balmain-global-overlay__close").forEach(root => {
      [root, ...root.querySelectorAll("[aria-label], [title]")].forEach(element => {
        for (const attr of ["aria-label", "title"]) {
          const current = element.getAttribute(attr);
          if (!current) continue;
          let records = chromeAttributeSources.get(element);
          if (!records) { records = new Map(); chromeAttributeSources.set(element, records); }
          const previous = records.get(attr);
          const source = previous && current === previous.rendered ? previous.source : current;
          let rendered = chromeText(source);
          const openBrand = source.match(/^Abrir (Akoni|JISCO|Silhouette|Balmain Eyewear|Alfred Kerbs)$/);
          if (openBrand && locale !== "es") rendered = (locale === "en" ? "Open " : "Ouvrir ") + openBrand[1];
          records.set(attr, {source, rendered});
          if (current !== rendered) element.setAttribute(attr, rendered);
        }
      });
      const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        const previous = chromeSources.get(node);
        const current = node.nodeValue;
        const source = previous && current === previous.rendered ? previous.source : current;
        const rendered = chromeText(source);
        chromeSources.set(node, {source, rendered});
        if (rendered !== current) node.nodeValue = rendered;
      }
    });
  }
  function links(root = document) {
    root.querySelectorAll("a[href]").forEach(link => {
      if (link.hasAttribute("download")) return;
      const next = localiseUrl(link.href);
      if (link.href !== next) link.href = next;
    });
  }
  function set(next, notify = true) {
    if (!supported.includes(next)) return;
    locale = next;
    remember();
    document.documentElement.lang = locale;
    const url = new URL(location.href);
    url.searchParams.set("lang", locale);
    if (url.href !== location.href) history.replaceState(history.state, "", url);
    links();
    chrome();
    if (notify && window.parent !== window) {
      let parentOrigin;
      try { parentOrigin = new URL(document.referrer).origin; } catch {}
      if (parentOrigin === "https://innova-boutique.com" || /^http:\/\/(?:127\.0\.0\.1|localhost):\d+$/.test(parentOrigin || ""))
        window.parent.postMessage({ type: "innova:catalog-language", lang: locale }, parentOrigin);
    }
  }
  window.INNOVA_LANGUAGE = { get locale() { return locale; }, set, url: localiseUrl, links };
  remember();
  document.documentElement.lang = locale;
  function start() {
    links();
    chrome();
    const observer = new MutationObserver(() => { links(); chrome(); });
    observer.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["href"] });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start, { once: true }); else start();
})();
