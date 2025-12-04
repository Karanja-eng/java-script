/** @type {import('tailwindcss').Config} */
export default  {
  content: [
   
    "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      fontFamily:{
        barricito: ['Barricito','cursive'],
        dosis: ['Dosis', 'sans-serif'],
        gruppo: ['Gruppo','cursive'],
        plexSerif: ['IBM Plex Serif', 'serif'],
        lobster: ['Lobster-Regular', 'cursive']

      },
      keyframes: {

        fadeIn: {
          '0%': { opacity: '0'},
          '100%': { opacity: '1'},
        },
      },
      animation: {
        'fade-in': 'fadeIn 1s ease-out forwards',
      },
    },
  },
  plugins: [],
};
