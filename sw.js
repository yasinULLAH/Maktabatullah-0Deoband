var CACHE_NAME = "deoband-shell-v2";
var SHELL_URLS = [
	"./",
	"./index.html",
	"./jquery.min.js",
	"./localforage.js",
	"./eng_ur_db.js",
	"./fatawa.js",
	"./icon.png",
	"./icons/icon-192.png",
	"./icons/icon-512.png",
	"./manifest.webmanifest"
];

self.addEventListener("install", function (event) {
	event.waitUntil(
		caches.open(CACHE_NAME).then(function (cache) {
			return cache.addAll(SHELL_URLS);
		}).then(function () {
			return self.skipWaiting();
		})
	);
});

self.addEventListener("activate", function (event) {
	event.waitUntil(
		caches.keys().then(function (keys) {
			return Promise.all(
				keys.map(function (key) {
					if (key !== CACHE_NAME) {
						return caches.delete(key);
					}
				})
			);
		}).then(function () {
			return self.clients.claim();
		})
	);
});

self.addEventListener("fetch", function (event) {
	var req = event.request;
	if (req.method !== "GET") { return; }
	var url = new URL(req.url);
	if (url.origin !== self.location.origin) { return; }
	if (/\/data\/.*\.json$/i.test(url.pathname) || /_qa\.jsonl?$/i.test(url.pathname) || /\.AM$/i.test(url.pathname)) {
		return;
	}
	if (req.mode === "navigate" || url.pathname.endsWith("/") || url.pathname.endsWith("/index.html")) {
		event.respondWith(
			fetch(req).then(function (res) {
				if (res && res.ok) {
					var copy = res.clone();
					caches.open(CACHE_NAME).then(function (cache) {
						cache.put("./index.html", copy);
					});
				}
				return res;
			}).catch(function () {
				return caches.match("./index.html").then(function (cached) {
					return cached || caches.match("./");
				});
			})
		);
		return;
	}
	event.respondWith(
		caches.match(req).then(function (cached) {
			if (cached) { return cached; }
			return fetch(req).then(function (res) {
				if (res && res.ok) {
					var copy = res.clone();
					caches.open(CACHE_NAME).then(function (cache) {
						cache.put(req, copy);
					});
				}
				return res;
			});
		})
	);
});
