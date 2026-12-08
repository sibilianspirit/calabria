const CANONICAL_ORIGIN = 'https://bestofcalabria.com';
const PAGES_HOST = 'calabria.pages.dev';

export async function onRequest(context) {
  const url = new URL(context.request.url);

  // Produkcyjny adres Cloudflare Pages dubluje serwis – stałe przekierowanie
  // na domenę główną z zachowaniem ścieżki i parametrów.
  if (url.hostname === PAGES_HOST) {
    return Response.redirect(CANONICAL_ORIGIN + url.pathname + url.search, 301);
  }

  const response = await context.next();

  // Wdrożenia podglądowe (<hash>.calabria.pages.dev) zostają dostępne, ale poza indeksem.
  if (url.hostname.endsWith('.pages.dev')) {
    response.headers.set('X-Robots-Tag', 'noindex, nofollow');
  }

  return response;
}
