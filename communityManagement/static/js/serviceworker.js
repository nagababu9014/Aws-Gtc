const CACHE_NAME = 'gated-community-v1';
const urlsToCache = [
    '/',
    '/static/icons/icon-192x192.png',
    '/static/icons/icon-512x512.png',
    '/static/icons/splash-512x512.png',
    '/static/css/style.css',  // your CSS file
    '/static/js/main.js',     // your custom JS if any
];

// Install Service Worker & Cache Files
self.addEventListener('install', function(event) {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(function(cache) {
                return cache.addAll(urlsToCache);
            })
    );
});

// Activate Service Worker & Cleanup old caches
self.addEventListener('activate', function(event) {
    event.waitUntil(
        caches.keys().then(function(cacheNames) {
            return Promise.all(
                cacheNames.filter(function(cacheName) {
                    return cacheName !== CACHE_NAME;
                }).map(function(cacheName) {
                    return caches.delete(cacheName);
                })
            );
        })
    );
});

// Fetch requests and serve from cache if available
self.addEventListener('fetch', function(event) {
    event.respondWith(
        caches.match(event.request)
            .then(function(response) {
                // If found in cache, return it
                if (response) {
                    return response;
                }
                // If not, fetch from network
                return fetch(event.request);
            })
    );
});
