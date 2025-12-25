import { createApp } from 'vue';
import App from './App.vue';
import router from './router';
import { initializeCsrfToken } from './api'; 
import apiClient from './api';

// Load external stylesheets
function loadExternalStyles(url, integrity, crossorigin) {
  const link = document.createElement('link');
  link.rel = 'stylesheet';
  link.href = url;
  if (integrity) link.integrity = integrity;
  if (crossorigin) link.crossOrigin = crossorigin;
  document.head.appendChild(link);
}
// Load external scripts
function loadExternalScript(url, integrity, crossorigin) {
  const script = document.createElement('script');
  script.src = url;
  if (integrity) script.integrity = integrity;
  if (crossorigin) script.crossOrigin = crossorigin;
  document.head.appendChild(script);
}
if ("serviceWorker" in navigator) {
  navigator.serviceWorker
    .register("/service-worker.js")
    .then((reg) => console.log("Service Worker registered:", reg))
    .catch((err) => console.error("Service Worker registration failed:", err));
}

loadExternalScript()
loadExternalScript("https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js", "sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz", "anonymous");
loadExternalStyles("https://getbootstrap.com/docs/5.3/assets/css/docs.css" );
loadExternalStyles("https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css", "sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH", "anonymous");
loadExternalStyles('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css');
loadExternalStyles('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');
document.body.style.all = "unset";

async function initializeApp() {
  try {

    await initializeCsrfToken();
    console.log('Main.js: CSRF token fetch completed.');

    const authToken = localStorage.getItem('token');
    if (authToken) {
      apiClient.defaults.headers.common['Authorization'] = `Bearer ${authToken}`;
      console.log('Main.js: JWT token set on Axios defaults.');
    }
    else {
      console.warn('Main.js: No JWT token found in localStorage. Some requests may fail until authenticated.');
    
    }

  } catch (error) {
    console.error('Main.js: Failed to fetch CSRF token (or set JWT token), proceeding without it (login/forms may fail):', error);
   
  }

  createApp(App)
    .use(router) 
    .mount('#app'); 
}

  const authToken = localStorage.getItem('token');
  if (!authToken) {
    router.push({ name: 'Login' }); 
  }

initializeApp();  