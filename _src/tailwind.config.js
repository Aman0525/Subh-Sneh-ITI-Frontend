/*
 * Tailwind CSS build for subhsnehiti.com (replaces the cdn.tailwindcss.com script).
 * After adding or changing Tailwind classes in any page, rebuild from the site folder:
 *
 *   npx -y tailwindcss@3.4.17 -c _src/tailwind.config.js -i _src/input.css -o all/site.css --minify
 *
 * then bump the ?v= number on the <link href="all/site.css?v=..."> tags and upload all/site.css.
 * This _src folder does not need to be uploaded (the server blocks it anyway).
 */
module.exports = {
  content: {
    relative: true,
    files: ['../*.html', '../Gallery/*.html', './preview/*.html', '../all/data-sections.js', '../all/forms.js'],
  },
  theme: { extend: {} },
  plugins: [],
};
