/**
 * SmartTrip – Authentication Module
 * Registration, login, session management (localStorage)
 */

const AUTH = {
    USERS_KEY: 'smarttrip_users',
    SESSION_KEY: 'smarttrip_session'
};

function hashPassword(password) {
    let hash = 0;
    for (let i = 0; i < password.length; i++) {
        hash = ((hash << 5) - hash) + password.charCodeAt(i);
        hash |= 0;
    }
    return 'st_' + Math.abs(hash).toString(36);
}

function getUsers() {
    return JSON.parse(localStorage.getItem(AUTH.USERS_KEY) || '[]');
}

function saveUsers(users) {
    localStorage.setItem(AUTH.USERS_KEY, JSON.stringify(users));
}

function getCurrentUser() {
    const raw = sessionStorage.getItem(AUTH.SESSION_KEY);
    return raw ? JSON.parse(raw) : null;
}

function isLoggedIn() {
    return getCurrentUser() !== null;
}

function setSession(user) {
    sessionStorage.setItem(AUTH.SESSION_KEY, JSON.stringify({
        name: user.name,
        email: user.email,
        phone: user.phone
    }));
}

function logout() {
    sessionStorage.removeItem(AUTH.SESSION_KEY);
    sessionStorage.removeItem('smarttrip_result');
    window.location.href = 'login.html';
}

function registerUser({ name, email, phone, password }) {
    const users = getUsers();
    const normalizedEmail = email.trim().toLowerCase();

    if (users.some(u => u.email === normalizedEmail)) {
        return { success: false, message: 'An account with this email already exists.' };
    }

    const user = {
        id: Date.now().toString(),
        name: name.trim(),
        email: normalizedEmail,
        phone: phone.trim(),
        password: hashPassword(password),
        createdAt: new Date().toISOString()
    };

    users.push(user);
    saveUsers(users);
    setSession(user);

    return { success: true, message: 'Registration successful! Redirecting to planner...' };
}

function loginUser(email, password) {
    const users = getUsers();
    const normalizedEmail = email.trim().toLowerCase();
    const user = users.find(u => u.email === normalizedEmail);

    if (!user || user.password !== hashPassword(password)) {
        return { success: false, message: 'Invalid email or password.' };
    }

    setSession(user);
    return { success: true, message: 'Login successful!' };
}

function requireAuth() {
    if (!isLoggedIn()) {
        const returnUrl = encodeURIComponent(window.location.pathname.split('/').pop() + window.location.search);
        window.location.href = `login.html?return=${returnUrl}`;
        return false;
    }
    return true;
}

function redirectIfLoggedIn(defaultPage = 'planner.html') {
    if (isLoggedIn()) {
        window.location.href = defaultPage;
    }
}

function updateNavbar() {
    const navLinks = document.querySelector('.nav-links');
    if (!navLinks) return;

    const currentPage = window.location.pathname.split('/').pop() || 'index.html';
    const user = getCurrentUser();

    if (user) {
        navLinks.innerHTML = `
            <li><a href="index.html" ${currentPage === 'index.html' ? 'class="active"' : ''}>Home</a></li>
            <li><a href="planner.html" ${currentPage === 'planner.html' ? 'class="active"' : ''}>Plan Trip</a></li>
            <li class="nav-user">👋 Hi, ${user.name.split(' ')[0]}</li>
            <li><a href="#" id="logoutBtn" class="btn-nav logout-btn">Logout</a></li>
        `;

        const logoutBtn = document.getElementById('logoutBtn');
        if (logoutBtn) {
            logoutBtn.addEventListener('click', (e) => {
                e.preventDefault();
                logout();
            });
        }
    } else {
        navLinks.innerHTML = `
            <li><a href="index.html" ${currentPage === 'index.html' ? 'class="active"' : ''}>Home</a></li>
            <li><a href="login.html" ${currentPage === 'login.html' ? 'class="active"' : ''}>Login</a></li>
            <li><a href="register.html" ${currentPage === 'register.html' ? 'class="active"' : ''} class="btn-nav">Register</a></li>
        `;
    }
}

function initAuth() {
    updateNavbar();

    const protectedPages = ['planner.html', 'result.html'];
    const currentPage = window.location.pathname.split('/').pop();

    if (protectedPages.includes(currentPage)) {
        requireAuth();
        personalizePage();
    }

    if (currentPage === 'login.html' || currentPage === 'register.html') {
        redirectIfLoggedIn();
    }
}

function personalizePage() {
    const user = getCurrentUser();
    if (!user) return;

    const welcomeEl = document.getElementById('userWelcome');
    if (welcomeEl) {
        welcomeEl.textContent = `Welcome back, ${user.name}!`;
    }

    const subtitleEl = document.getElementById('userSubtitle');
    if (subtitleEl) {
        subtitleEl.textContent = `Let's plan your next adventure, ${user.name.split(' ')[0]}.`;
    }
}

function initRegisterForm() {
    const form = document.getElementById('registerForm');
    if (!form) return;

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        clearAuthErrors();

        const name = document.getElementById('regName').value;
        const email = document.getElementById('regEmail').value;
        const phone = document.getElementById('regPhone').value;
        const password = document.getElementById('regPassword').value;
        const confirm = document.getElementById('regConfirm').value;

        let valid = true;

        if (name.trim().length < 2) {
            showAuthError('nameError', 'Please enter your full name');
            valid = false;
        }

        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
            showAuthError('emailError', 'Please enter a valid email address');
            valid = false;
        }

        if (!/^\d{10}$/.test(phone.replace(/\s/g, ''))) {
            showAuthError('phoneError', 'Phone number must be 10 digits');
            valid = false;
        }

        if (password.length < 6) {
            showAuthError('passwordError', 'Password must be at least 6 characters');
            valid = false;
        }

        if (password !== confirm) {
            showAuthError('confirmError', 'Passwords do not match');
            valid = false;
        }

        if (!valid) return;

        const result = registerUser({ name, email, phone: phone.replace(/\s/g, ''), password });

        if (result.success) {
            showAuthSuccess('registerSuccess', result.message);
            setTimeout(() => {
                window.location.href = 'planner.html';
            }, 1200);
        } else {
            showAuthError('emailError', result.message);
        }
    });
}

function initLoginForm() {
    const form = document.getElementById('loginForm');
    if (!form) return;

    const params = new URLSearchParams(window.location.search);
    if (params.get('registered') === '1') {
        showAuthSuccess('loginSuccess', 'Account created! Please log in to continue.');
    }

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        clearAuthErrors();

        const email = document.getElementById('loginEmail').value;
        const password = document.getElementById('loginPassword').value;

        if (!email.trim()) {
            showAuthError('loginEmailError', 'Please enter your email');
            return;
        }

        if (!password) {
            showAuthError('loginPasswordError', 'Please enter your password');
            return;
        }

        const result = loginUser(email, password);

        if (result.success) {
            showAuthSuccess('loginSuccess', result.message);
            const returnUrl = params.get('return') || 'planner.html';
            setTimeout(() => {
                window.location.href = decodeURIComponent(returnUrl);
            }, 800);
        } else {
            showAuthError('loginEmailError', result.message);
        }
    });
}

function clearAuthErrors() {
    document.querySelectorAll('.error-msg').forEach(el => el.textContent = '');
    document.querySelectorAll('.success-msg').forEach(el => {
        el.textContent = '';
        el.classList.add('hidden');
    });
}

function showAuthError(id, message) {
    const el = document.getElementById(id);
    if (el) el.textContent = message;
}

function showAuthSuccess(id, message) {
    const el = document.getElementById(id);
    if (el) {
        el.textContent = message;
        el.classList.remove('hidden');
    }
}
