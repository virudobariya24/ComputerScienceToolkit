/**
 * Shared JWT & login helper for Public Website, User Panel, and Web Admin.
 */
const AuthHelper = (function () {
  const ACCESS_KEY = 'cst_access_token';
  const REFRESH_KEY = 'cst_refresh_token';
  const STAFF_KEY = 'cst_is_staff';
  const USERNAME_KEY = 'cst_username';
  const ROLE_KEY = 'cst_role';

  function getAccessToken() {
    return localStorage.getItem(ACCESS_KEY);
  }

  function getRefreshToken() {
    return localStorage.getItem(REFRESH_KEY);
  }

  function setTokens(access, refresh) {
    if (access) localStorage.setItem(ACCESS_KEY, access);
    if (refresh) localStorage.setItem(REFRESH_KEY, refresh);
    syncNav();
  }

  function clearTokens() {
    localStorage.removeItem(ACCESS_KEY);
    localStorage.removeItem(REFRESH_KEY);
    localStorage.removeItem(STAFF_KEY);
    localStorage.removeItem(USERNAME_KEY);
    localStorage.removeItem(ROLE_KEY);
    syncNav();
  }

  function isAuthenticated() {
    return Boolean(getAccessToken());
  }

  function isInUserPanel() {
    return window.location.pathname.startsWith('/panel');
  }

  async function fetchAccountInfo() {
    const token = getAccessToken();
    if (!token) return false;
    try {
      const res = await fetch('/api/accounts/me/', {
        headers: { Authorization: 'Bearer ' + token },
      });
      if (!res.ok) return false;
      const payload = await res.json();
      const info = (payload && payload.data) || {};
      const isStaff = Boolean(info.is_staff);
      localStorage.setItem(STAFF_KEY, isStaff ? '1' : '0');
      if (info.username) localStorage.setItem(USERNAME_KEY, info.username);
      if (info.role) localStorage.setItem(ROLE_KEY, info.role);
      return true;
    } catch (e) {
      return false;
    }
  }

  async function login(username, password) {
    const response = await fetch('/api/auth/token/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: username, password: password }),
    });
    const data = await response.json().catch(function () { return {}; });
    if (!response.ok) {
      const msg = (data.error && data.error.message) || data.detail || 'Invalid username or password';
      throw new Error(msg);
    }
    localStorage.setItem(USERNAME_KEY, username);
    setTokens(data.access, data.refresh);
    await fetchAccountInfo();
    syncNav();
    return data;
  }

  async function refreshAccessToken() {
    const refresh = getRefreshToken();
    if (!refresh) return false;
    const response = await fetch('/api/auth/token/refresh/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh: refresh }),
    });
    if (!response.ok) {
      clearTokens();
      return false;
    }
    const data = await response.json();
    setTokens(data.access, data.refresh || refresh);
    return true;
  }

  function logout() {
    clearTokens();
    window.location.href = '/login/';
  }

  function syncAdminLinks() {
    const adminEls = document.querySelectorAll('[data-admin-only]');
    const showAdmin = !isInUserPanel() && isAuthenticated() && localStorage.getItem(STAFF_KEY) === '1';
    adminEls.forEach(function (el) {
      if (showAdmin) {
        el.classList.remove('hidden');
      } else {
        el.classList.add('hidden');
      }
    });
  }

  function syncProfileUI() {
    const username = localStorage.getItem(USERNAME_KEY) || 'Account';
    const role = localStorage.getItem(ROLE_KEY) || (localStorage.getItem(STAFF_KEY) === '1' ? 'admin' : 'student');
    const initial = username.charAt(0).toUpperCase();
    const avatarEl = document.getElementById('profile-avatar');
    const dropAvatarEl = document.getElementById('profile-dropdown-avatar');
    const usernameEl = document.getElementById('profile-username');
    const dropNameEl = document.getElementById('profile-dropdown-name');
    const dropRoleEl = document.getElementById('profile-dropdown-role');

    if (avatarEl) avatarEl.textContent = initial;
    if (dropAvatarEl) dropAvatarEl.textContent = initial;
    if (usernameEl) usernameEl.textContent = username;
    if (dropNameEl) dropNameEl.textContent = username;
    if (dropRoleEl) dropRoleEl.textContent = role.charAt(0).toUpperCase() + role.slice(1);
  }

  function closeProfileDropdown() {
    const dropdown = document.getElementById('profile-dropdown');
    const btn = document.getElementById('profile-menu-btn');
    if (dropdown) dropdown.classList.add('hidden');
    if (btn) btn.setAttribute('aria-expanded', 'false');
  }

  function syncNav() {
    const loginLink = document.getElementById('nav-login-link');
    const profileMenu = document.getElementById('nav-profile-menu');
    if (loginLink && profileMenu) {
      if (isAuthenticated()) {
        loginLink.classList.add('hidden');
        profileMenu.classList.remove('hidden');
        syncProfileUI();
      } else {
        loginLink.classList.remove('hidden');
        profileMenu.classList.add('hidden');
        closeProfileDropdown();
      }
    }
    syncAdminLinks();
  }

  function initNavToggle() {
    const toggle = document.getElementById('nav-toggle');
    const nav = document.getElementById('main-nav');
    if (!toggle || !nav) return;

    toggle.addEventListener('click', function () {
      const isOpen = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
  }

  function initProfileMenu() {
    const menu = document.getElementById('nav-profile-menu');
    const btn = document.getElementById('profile-menu-btn');
    const dropdown = document.getElementById('profile-dropdown');
    if (!menu || !btn || !dropdown) return;

    btn.addEventListener('click', function (event) {
      event.stopPropagation();
      const willOpen = dropdown.classList.contains('hidden');
      dropdown.classList.toggle('hidden', !willOpen);
      btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
    });

    document.addEventListener('click', function (event) {
      if (!menu.contains(event.target)) {
        closeProfileDropdown();
      }
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') {
        closeProfileDropdown();
      }
    });
  }

  document.addEventListener('DOMContentLoaded', async function () {
    syncNav();
    initNavToggle();
    initProfileMenu();
    if (isAuthenticated() && (localStorage.getItem(STAFF_KEY) === null || !localStorage.getItem(USERNAME_KEY))) {
      await fetchAccountInfo();
      syncNav();
    }
  });

  return {
    login: login,
    logout: logout,
    getAccessToken: getAccessToken,
    getRefreshToken: getRefreshToken,
    refreshAccessToken: refreshAccessToken,
    isAuthenticated: isAuthenticated,
    clearTokens: clearTokens,
  };
})();

window.AuthHelper = AuthHelper;
