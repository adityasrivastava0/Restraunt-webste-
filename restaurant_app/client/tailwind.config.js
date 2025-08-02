module.exports = {
  purge: ['./src/**/*.{js,jsx,ts,tsx}', './public/index.html'],
  darkMode: 'class', // or 'media' or 'class'
  theme: {
    extend: {
      colors: {
        primary: {
          light: '#f97316',
          DEFAULT: '#ea580c',
          dark: '#c2410c',
        },
        secondary: {
          light: '#f59e0b',
          DEFAULT: '#d97706',
          dark: '#b45309',
        },
      },
    },
  },
  variants: {
    extend: {},
  },
  plugins: [],
}
