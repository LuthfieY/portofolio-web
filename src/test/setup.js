import '@testing-library/jest-dom';
import React from 'react';

// Mock IntersectionObserver (used by Framer Motion)
global.IntersectionObserver = class IntersectionObserver {
    constructor(cb, options) { }
    observe() { return null; }
    disconnect() { return null; }
    unobserve() { return null; }
};

// Mock window.scrollTo
global.scrollTo = () => { };
window.scrollTo = () => { };
