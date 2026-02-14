import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import App from '../App';

describe('App Component', () => {
    it('renders without crashing', () => {
        render(
            <MemoryRouter>
                <App />
            </MemoryRouter>
        );
        // Since we don't know exact text content on Home, just ensuring it renders is a good start.
        // We can search for something we know exists, like the N8NChatbot or generic structure.
        // Or just pass if no error is thrown.
        expect(document.body).toBeInTheDocument();
    });
});
