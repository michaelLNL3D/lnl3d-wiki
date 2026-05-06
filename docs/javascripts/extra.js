// Make the site title ("LNL3D Wiki") navigate to the wiki homepage
// while the logo keeps its default link to lnl3d.com
document.addEventListener("DOMContentLoaded", function () {
  var title = document.querySelector(".md-header__title");
  if (title) {
    title.addEventListener("click", function (e) {
      // Don't interfere if they clicked an actual link inside
      if (e.target.closest("a")) return;
      window.location.href = "/";
    });
  }
});
