/* Talk UI progressive enhancement. Everything works without this file: audio falls back to native controls. */
(function () {
  "use strict";

  function formatTime(seconds) {
    if (!isFinite(seconds)) return "0:00";
    var s = Math.floor(seconds % 60);
    return Math.floor(seconds / 60) + ":" + (s < 10 ? "0" : "") + s;
  }

  function enhanceAudio(root) {
    var audio = root.querySelector("audio");
    var controls = root.querySelector(".tk-audio__controls");
    if (!audio || !controls) return;

    var toggle = controls.querySelector('[data-action="toggle"]');
    var toggleLabel = toggle.querySelector('[data-role="toggle-label"]');
    var playIcon = toggle.querySelector("svg");
    var current = controls.querySelector('[data-role="current"]');
    var duration = controls.querySelector('[data-role="duration"]');
    var speedButtons = controls.querySelectorAll('[data-action="speed"]');

    var PLAY = '<polygon points="6 3 20 12 6 21 6 3"/>';
    var PAUSE = '<rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/>';

    audio.removeAttribute("controls");
    controls.hidden = false;

    function syncToggle() {
      var playing = !audio.paused && !audio.ended;
      toggleLabel.textContent = playing ? "Pause" : "Play";
      playIcon.innerHTML = playing ? PAUSE : PLAY;
    }

    toggle.addEventListener("click", function () {
      if (audio.paused || audio.ended) {
        var p = audio.play();
        if (p && p.catch) p.catch(function () { syncToggle(); });
      } else {
        audio.pause();
      }
    });

    controls.querySelector('[data-action="replay"]').addEventListener("click", function () {
      audio.currentTime = Math.max(0, audio.currentTime - 10);
    });

    speedButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        audio.playbackRate = parseFloat(btn.getAttribute("data-speed"));
        speedButtons.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      });
    });

    ["play", "pause", "ended"].forEach(function (evt) { audio.addEventListener(evt, syncToggle); });
    audio.addEventListener("timeupdate", function () { current.textContent = formatTime(audio.currentTime); });
    audio.addEventListener("loadedmetadata", function () { duration.textContent = formatTime(audio.duration); });
    if (audio.readyState >= 1) duration.textContent = formatTime(audio.duration);
  }

  function init() {
    document.querySelectorAll("[data-tk-audio]").forEach(enhanceAudio);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
