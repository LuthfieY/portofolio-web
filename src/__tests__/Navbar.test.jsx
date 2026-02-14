import { render, screen, fireEvent } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect, vi } from 'vitest';
import Navbar from '../components/Navbar';

// Mock Lucide React icons
vi.mock('lucide-react', () => ({
    Menu: () => <div data-testid="menu-icon">MenuIcon</div>,
    X: () => <div data-testid="close-icon">CloseIcon</div>,
    Github: () => <div data-testid="github-icon">GithubIcon</div>,
    Code2: () => <div data-testid="code-icon">CodeIcon</div>,
    Home: () => <div data-testid="home-icon">HomeIcon</div>,
    User: () => <div data-testid="user-icon">UserIcon</div>,
    Briefcase: () => <div data-testid="briefcase-icon">BriefcaseIcon</div>,
    Mail: () => <div data-testid="mail-icon">MailIcon</div>
}));

describe('Navbar Component', () => {
    it('renders navigation links', () => {
        render(
            <MemoryRouter>
                <Navbar />
            </MemoryRouter>
        );

        expect(screen.getByText('Home')).toBeInTheDocument();
        expect(screen.getByText('About')).toBeInTheDocument();
        expect(screen.getByText('Projects')).toBeInTheDocument();
    });

    // Mobile menu is handled via CSS (hiding labels), not a JS toggle
    it('renders responsive icons', () => {
        render(
            <MemoryRouter>
                <Navbar />
            </MemoryRouter>
        );
        expect(screen.getByTestId('home-icon')).toBeInTheDocument();
        expect(screen.getByTestId('user-icon')).toBeInTheDocument();
        expect(screen.getByTestId('briefcase-icon')).toBeInTheDocument();
    });
});
