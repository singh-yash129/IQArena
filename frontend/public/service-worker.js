self.addEventListener("install", () => {
  console.log("Service worker installed");
});

self.addEventListener("fetch", (event) => {
  // Default fetch behavior
});
