// Very small CSRF helper for Django
(function(){
  function getCookie(name) {
    const v = document.cookie.split(";").map(v=>v.trim()).find(v=>v.startsWith(name+"="));
    return v ? decodeURIComponent(v.split("=")[1]) : "";
  }
  window.csrfToken = getCookie("csrftoken");
})();
