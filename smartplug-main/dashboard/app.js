(function(){
  const meta = document.querySelector('meta[name="csrf-token"]');
  window.csrfToken = meta ? meta.content : "";

  // Optional cookie fallback (not needed if meta is present, and cookie is HttpOnly anyway)
  if (!window.csrfToken) {
    function getCookie(name) {
      const v = document.cookie.split(";").map(v=>v.trim()).find(v=>v.startsWith(name+"="));
      return v ? decodeURIComponent(v.split("=")[1]) : "";
    }
    window.csrfToken = getCookie("csrftoken");
  }
})();
