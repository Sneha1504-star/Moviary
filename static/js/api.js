/**
 * MOVIARY - API Module
 * Handles all API communications with the Flask backend
 */

const API = {
    baseUrl: '',

    /**
     * Fetch all movies
     */
    async getMovies() {
        try {
            const response = await fetch(`${this.baseUrl}/api/movies`);
            if (!response.ok) throw new Error('Failed to fetch movies');
            const data = await response.json();
            return data.movies;
        } catch (error) {
            console.error('Error fetching movies:', error);
            throw error;
        }
    },

    /**
     * Get recommendations for a movie
     */
    async getRecommendations(movieTitle) {
        try {
            const response = await fetch(`${this.baseUrl}/api/recommend`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ movie: movieTitle }),
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to get recommendations');
            }

            const data = await response.json();
            return data.recommendations;
        } catch (error) {
            console.error('Error getting recommendations:', error);
            throw error;
        }
    },

    /**
     * Get random movies for discover section
     */
    async getRandomMovies() {
        try {
            const response = await fetch(`${this.baseUrl}/api/random`);
            if (!response.ok) throw new Error('Failed to fetch random movies');
            const data = await response.json();
            return data.movies;
        } catch (error) {
            console.error('Error fetching random movies:', error);
            throw error;
        }
    },

    /**
     * Get details for a specific movie
     */
    async getMovieDetails(movieTitle) {
        try {
            const response = await fetch(`${this.baseUrl}/api/movie/${encodeURIComponent(movieTitle)}`);
            if (!response.ok) throw new Error('Failed to fetch movie details');
            return await response.json();
        } catch (error) {
            console.error('Error fetching movie details:', error);
            throw error;
        }
    }
};

window.API = API;
