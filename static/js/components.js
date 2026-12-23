/**
 * MOVIARY - UI Components
 */

const Components = {
    starIcon: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>`,

    /**
     * Create movie card HTML
     */
    createMovieCard(movie, showButton = true) {
        const year = Utils.getYear(movie.release_date);
        const rating = Utils.formatRating(movie.rating);
        const title = Utils.escapeHtml(movie.title);
        const buttonHtml = showButton ? `
            <button class="movie-card-btn" data-movie="${title}">
                <span>Find Similar</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path>
                </svg>
            </button>` : '';

        return `
            <article class="movie-card animate-fade-in-up" data-movie="${title}">
                <div class="movie-card-poster">
                    <img src="${movie.poster}" alt="${title}" loading="lazy" onerror="this.src='https://via.placeholder.com/500x750?text=No+Poster'">
                    <div class="movie-card-overlay"></div>
                    <div class="movie-card-rating">${this.starIcon}<span>${rating}</span></div>
                    ${buttonHtml}
                </div>
                <div class="movie-card-content">
                    <h3 class="movie-card-title">${title}</h3>
                    <span class="movie-card-year">${year}</span>
                </div>
            </article>`;
    },

    /**
     * Create selected movie card HTML
     */
    createSelectedMovieCard(movie) {
        const year = Utils.getYear(movie.release_date);
        const rating = Utils.formatRating(movie.rating);
        const title = Utils.escapeHtml(movie.title);
        const overview = Utils.escapeHtml(movie.overview || 'No overview available');
        const genres = (movie.genres || []).map(g => `<span class="genre-tag">${Utils.escapeHtml(g)}</span>`).join('');

        return `
            <div class="selected-movie-poster">
                <img src="${movie.poster}" alt="${title}" onerror="this.src='https://via.placeholder.com/500x750?text=No+Poster'">
            </div>
            <div class="selected-movie-info">
                <h3 class="selected-movie-title">${title}</h3>
                <div class="selected-movie-meta">
                    <div class="movie-rating">${this.starIcon}<span>${rating}</span></div>
                    <span class="movie-year">${year}</span>
                </div>
                ${genres ? `<div class="movie-genres">${genres}</div>` : ''}
                <p class="selected-movie-overview">${overview}</p>
            </div>`;
    },

    /**
     * Create dropdown item HTML
     */
    createDropdownItem(movie) {
        return `
            <div class="dropdown-item" data-movie="${Utils.escapeHtml(movie)}">
                <div class="dropdown-item-icon">🎬</div>
                <span class="dropdown-item-text">${Utils.escapeHtml(movie)}</span>
            </div>`;
    },

    /**
     * Create skeleton cards
     */
    createSkeletons(count) {
        return Array(count).fill('<div class="movie-skeleton"></div>').join('');
    },

    /**
     * Show toast notification
     */
    showToast(message, type = 'info') {
        const container = document.getElementById('toastContainer');
        const icons = { success: '✅', error: '❌', info: 'ℹ️' };
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `
            <span class="toast-icon">${icons[type]}</span>
            <span class="toast-message">${Utils.escapeHtml(message)}</span>
            <button class="toast-close">✕</button>`;

        container.appendChild(toast);
        toast.querySelector('.toast-close').addEventListener('click', () => toast.remove());
        setTimeout(() => toast.remove(), 5000);
    }
};

window.Components = Components;
