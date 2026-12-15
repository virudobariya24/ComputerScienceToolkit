/**
 * Shared API helper for Django REST Framework + JWT endpoints.
 */
const ApiClient = (function () {
  function getCookie(name) {
    const match = document.cookie.match(new RegExp('(^| )' + name + '=([^;]+)'));
    return match ? decodeURIComponent(match[2]) : null;
  }

  async function request(url, options) {
    const opts = Object.assign({ method: 'GET', headers: {} }, options || {});
    const headers = Object.assign({ 'Content-Type': 'application/json' }, opts.headers);

    const token = window.AuthHelper ? window.AuthHelper.getAccessToken() : null;
    if (token && !headers.Authorization) {
      headers.Authorization = 'Bearer ' + token;
    }

    if (opts.method !== 'GET' && !headers['X-CSRFToken']) {
      const csrf = getCookie('csrftoken');
      if (csrf) headers['X-CSRFToken'] = csrf;
    }

    let response = await fetch(url, Object.assign({}, opts, { headers: headers }));

    // Attempt one silent JWT refresh on 401
    if (response.status === 401 && window.AuthHelper && window.AuthHelper.getRefreshToken()) {
      const refreshed = await window.AuthHelper.refreshAccessToken();
      if (refreshed) {
        headers.Authorization = 'Bearer ' + window.AuthHelper.getAccessToken();
        response = await fetch(url, Object.assign({}, opts, { headers: headers }));
      }
    }

    const payload = await response.json().catch(function () { return {}; });
    if (!response.ok) {
      const msg = (payload.error && payload.error.message) || payload.detail || 'Request failed';
      throw new Error(msg);
    }
    return payload;
  }

  return {
    get: function (url) { return request(url, { method: 'GET' }); },
    post: function (url, body) { return request(url, { method: 'POST', body: JSON.stringify(body) }); },
    put: function (url, body) { return request(url, { method: 'PUT', body: JSON.stringify(body) }); },
    del: function (url) { return request(url, { method: 'DELETE' }); },
  };
})();

window.ApiClient = ApiClient;
