/* Yomi-Office Open Source website – tự lấy bản phát hành mới nhất (trang Tải Xuống).
   Trang vẫn dùng được đầy đủ khi tắt JavaScript (bản WordPress không có JS). */
(function () {
  document.addEventListener('DOMContentLoaded', function () {
    // [data-latest-version]: hiện số phiên bản mới nhất từ GitHub Releases (không bắt buộc — có sẵn giá trị tĩnh)
    var els = document.querySelectorAll('[data-latest-version]');
    if (els.length && window.fetch) {
      fetch('https://api.github.com/repos/YomiHub-Project/Yomi-Office-Open-Source/releases/latest').then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        if (j && j.tag_name) Array.prototype.forEach.call(els, function (e) { e.textContent = j.tag_name; });
      }).catch(function () {});
    }
  });
})();
