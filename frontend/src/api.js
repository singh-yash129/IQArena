import axios from 'axios';
import router from './router';


const initialAuthToken = localStorage.getItem('token');


const apiClient = axios.create({
  baseURL: 'http://127.0.0.1:5000', 
  withCredentials: true, 
});


if (initialAuthToken) {
  apiClient.defaults.headers.common['Authorization'] = `Bearer ${initialAuthToken}`;
  console.log('API Client: JWT token set on Axios defaults during initialization.');
}

if (!initialAuthToken) {
  console.warn('API Client: No JWT token found in localStorage. Some requests may fail until authenticated.');

}

let csrfTokenPromise = null;


const doFetchCsrfToken = async () => {
  try {
    const response = await apiClient.get('/csrf-token'); 
    console.log('API Client: CSRF token fetched successfully.');
    return response.data.csrf_token; 
  } catch (error) {
    console.error('API Client: FATAL: Could not fetch CSRF token. Forms will not work.', error);
    return Promise.reject(error);
  }
};

/**
 * Initializes the CSRF token fetch process. Call this once when your app starts.
 * It will only trigger the actual fetch if it hasn't been started already.
 *
 * @returns {Promise<string>} A promise that resolves with the CSRF token.
 */
export function initializeCsrfToken() {
  if (!csrfTokenPromise) {
    csrfTokenPromise = doFetchCsrfToken();
  }
  return csrfTokenPromise; // Always return the promise
}

apiClient.interceptors.request.use(
  async (config) => { 

    const currentAuthToken = localStorage.getItem('token');
    if (currentAuthToken && config.headers['Authorization'] !== `Bearer ${currentAuthToken}`) {
       
        config.headers['Authorization'] = `Bearer ${currentAuthToken}`;
        apiClient.defaults.headers.common['Authorization'] = `Bearer ${currentAuthToken}`;
    }


    const csrfMethods = ['POST', 'PUT', 'DELETE'];
    if (csrfMethods.includes(config.method.toUpperCase())) {
      if (!csrfTokenPromise) {
        console.warn('API Client: CSRF token initialization not yet started. Initiating now within interceptor.');
        initializeCsrfToken(); 
      }

      try {
   
        const token = await csrfTokenPromise;
        if (token) {
          config.headers['X-CSRF-Token'] = token;
        } else {
          console.error('API Client: CSRF token is null despite promise resolution. Request proceeding without token.');
        }
      } catch (e) {
        console.error('API Client: Failed to attach CSRF token due to an error during fetch:', e);
      }
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default apiClient;