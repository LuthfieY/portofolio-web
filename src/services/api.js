// In production, backend is served from /api, in development use VITE_API_URL or backend port
export const API_URL = import.meta.env.VITE_API_URL ||
    (import.meta.env.PROD ? window.location.origin : 'http://localhost:8000');

const handleResponse = async (response) => {
    if (!response.ok) {
        if (response.status === 401) {
            // Only redirect if not already on the login page to avoid refreshing the login form on failure
            if (window.location.pathname !== '/login') {
                window.location.href = '/login';
            }
        }
        const error = await response.json().catch(() => ({ detail: 'An error occurred' }));
        throw new Error(error.detail || 'API request failed');
    }
    return response.json();
};

export const api = {
    login: async (username, password) => {
        // Uses form-urlencoded for OAuth2 password flow compatibility
        const formData = new URLSearchParams();
        formData.append('username', username);
        formData.append('password', password);

        const response = await fetch(`${API_URL}/api/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            credentials: 'include',
            body: formData,
        });
        return handleResponse(response);
    },

    checkAuth: async () => {
        const response = await fetch(`${API_URL}/api/auth/me`, {
            method: 'GET',
            credentials: 'include',
        });
        return handleResponse(response);
    },

    logout: async () => {
        const response = await fetch(`${API_URL}/api/auth/logout`, {
            method: 'POST',
            credentials: 'include',
        });
        return handleResponse(response);
    },

    getProjects: async () => {
        const response = await fetch(`${API_URL}/api/project/`, {
            method: 'GET',
            credentials: 'include',
        });
        return handleResponse(response);
    },

    createProject: async (formData) => {
        const response = await fetch(`${API_URL}/api/project/`, {
            method: 'POST',
            credentials: 'include',
            body: formData, // Sending FormData directly
        });
        return handleResponse(response);
    },

    updateProject: async (id, projectData) => {
        const fetchOptions = {
            method: 'PUT',
            credentials: 'include',
        };

        // If projectData is FormData, let browser set Content-Type
        // If it's plain object, convert to JSON and set Content-Type
        if (projectData instanceof FormData) {
            fetchOptions.body = projectData;
        } else {
            fetchOptions.headers = { 'Content-Type': 'application/json' };
            fetchOptions.body = JSON.stringify(projectData);
        }

        const response = await fetch(`${API_URL}/api/project/${id}`, fetchOptions);
        return handleResponse(response);
    },

    deleteProject: async (id) => {
        const response = await fetch(`${API_URL}/api/project/${id}`, {
            method: 'DELETE',
            credentials: 'include',
        });
        // Delete might return 204 No Content, which json() fails on.
        if (response.status === 204) return true;
        return handleResponse(response);
    }
};

