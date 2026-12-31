var CACHE_NAME = "deoband-shell-v3";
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
	"./icons/icon-maskable-512.png",
	"./manifest.webmanifest"
];

self.addEventListener("install", function (event) {
	event.waitUntil(
		caches.open(CACHE_NAME).then(function (cache) {
			/* Cache each shell file individually so one failure cannot abort the install.
			   "reload" bypasses the HTTP cache to guarantee fresh copies. */
			return Promise.all(SHELL_URLS.map(function (url) {
				return fetch(new Request(url, { cache: "reload" })).then(function (res) {
					if (res && (res.ok || res.type === "opaque")) {
						return cache.put(url, res);
					}
				}).catch(function () {});
			}));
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

self.addEventListener("message", function (event) {
	if (event.data && event.data.type === "SKIP_WAITING") {
		self.skipWaiting();
	}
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
			caches.match("./index.html").then(function (cached) {
				var refresh = fetch(req).then(function (res) {
					if (res && res.ok) {
						var copy = res.clone();
						caches.open(CACHE_NAME).then(function (cache) {
							cache.put("./index.html", copy);
						});
					}
					return res;
				}).catch(function () { return null; });
				if (cached) { return cached; }
				return refresh.then(function (res) {
					if (res && res.ok) { return res; }
					return caches.match("./").then(function (root) {
						return root || new Response(
							"<!DOCTYPE html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>آف لائن</title></head><body style='font-family:Tahoma,sans-serif;text-align:center;padding:48px 20px'><h2>انٹرنیٹ سے رابطہ نہیں ہے</h2><p>براہ کرم ایک بار انٹرنیٹ سے ایپ کھولیں تاکہ مکمل ڈیٹا آف لائن محفوظ ہو جائے۔</p></body></html>",
							{ status: 200, headers: { "Content-Type": "text/html; charset=utf-8" } }
						);
					});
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
