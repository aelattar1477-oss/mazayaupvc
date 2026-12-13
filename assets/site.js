// MAZAYA static site: mobile menu, WhatsApp quote forms, old #/ links.
(function () {
  var WA_NUMBER = "201008082544";
  var ROOT = document.body.getAttribute("data-root") || "./";
  var REFS = {"product": {"casement-window": ["شباك مفصلي", "شباك مفصلي"], "tilt-turn-window": ["شباك مفصلي قلّاب (فتحتين)", "شباك مفصلي"], "sliding-window": ["شباك جرّار ضلفتين", "شباك جرّار"], "sliding-window-3": ["شباك جرّار ٣ ضلف", "شباك جرّار"], "balcony-door": ["باب بلكونة مفصلي", "باب بلكونة / تراس"], "sliding-door": ["باب جرّار للفتحات الكبيرة", "باب بلكونة / تراس"], "balcony-straight": ["تقفيلة بلكونة مستقيمة", "تقفيلة بلكونة"], "balcony-polygon": ["تقفيلة بلكونة متعددة الأضلاع", "تقفيلة بلكونة"]}, "project": {"residential-building": ["شبابيك UPVC لواجهة عمارة سكنية", "أكتر من نوع"], "villa-facade": ["شبابيك وأبواب UPVC لواجهة فيلا", "أكتر من نوع"], "kitchen-window": ["شباك UPVC أبيض بتقسيمات — مطبخ", ""], "balcony-door": ["باب بلكونة UPVC أبيض بتقسيمات", "باب بلكونة / تراس"], "villa-garden-doors": ["أبواب جرّارة UPVC على الجنينة — فيلا", "باب بلكونة / تراس"]}, "item": {"cmxg2jc1p0009x77dk7pl98uv": "قطاع حلق (Frame)", "cmxg2jc1p000ax77dvcqmxl2f": "قطاع ضلفة مفصلي (Sash)", "cmxg2jc1p000bx77dwmwsoemy": "قطاع وسط (Mullion)", "cmxg2jc1p000cx77dmup4jy7u": "قطاعات جرّار", "cmxg2jc1p000dx77d2n9xl3iv": "مقابض شبابيك وأبواب", "cmxg2jc1p000ex77d1rjt6tr8": "مفصلات ضلف وأبواب", "cmxg2jc1p000fx77ddzvtm5fy": "أطقم غلق متعددة النقاط", "cmxg2jc1p000gx77dc8r2m9hw": "عجل وإكسسوارات جرّار", "cmxg2jc1p000hx77du31tw8lp": "حديد تقوية حلق", "cmxg2jc1p000ix77d9j188eo8": "حديد تقوية ضلفة", "cmxg2jc1p000jx77dz8dq6hgc": "حديد تقوية وسط"}};
  var PROJECTS = ["residential-building", "villa-facade", "kitchen-window", "balcony-door", "villa-garden-doors"];

  // Old single-page links (#/products, #/contact@quote ...) -> real pages.
  var GROUP = { profile: "wintech", accessory: "accessories", steel: "steel" };
  var CAT = { casement: "windows/#casement", sliding: "windows/#sliding", door: "doors/", balcony: "balcony-enclosure/" };
  function mapRoute(r) {
    var anchor = null;
    if (r.indexOf("@") > -1) { anchor = r.split("@")[1]; r = r.split("@")[0]; }
    var path = r.split("?")[0], p = new URLSearchParams(r.split("?")[1] || ""), out;
    if (path === "/products" && CAT[anchor]) return CAT[anchor];
    if (path === "/" || path === "") out = "";
    else if (path === "/factory-supplies" && GROUP[p.get("group")]) out = "factory-supplies/" + GROUP[p.get("group")] + "/";
    else if (path === "/projects" || path.indexOf("/projects/") === 0) {
      var slug = path.split("/")[2];
      out = PROJECTS.indexOf(slug) > -1 ? "projects/" + slug + "/" : "projects/";
    }
    else if (path === "/contact") {
      out = p.get("type") === "factory" ? "contact/factory/" : "contact/";
      var q = [];
      ["product", "project", "item"].forEach(function (k) { if (p.get(k)) q.push(k + "=" + encodeURIComponent(p.get(k))); });
      if (q.length) out += "?" + q.join("&");
    } else out = path.replace(/^\/|\/$/g, "") + "/";
    return out + (anchor ? "#" + anchor : "");
  }
  var h = decodeURIComponent(location.hash.slice(1));
  if (h[0] === "/") { location.replace(ROOT + mapRoute(h)); return; }

  // Keep the ad campaign name while the visitor moves between pages.
  var params = new URLSearchParams(location.search);
  try {
    if (params.get("utm_campaign")) sessionStorage.setItem("utm_campaign", params.get("utm_campaign"));
  } catch (e) {}
  function campaign() {
    try { return params.get("utm_campaign") || sessionStorage.getItem("utm_campaign"); } catch (e) { return params.get("utm_campaign"); }
  }

  function waLink(msg) { return "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(msg); }
  function field(form, name) {
    var el = form.querySelector('[name="' + name + '"]');
    return el && el.value ? el.value.trim() : "";
  }

  // Prefill the quote form from ?product= / ?project= / ?item=
  function prefill(form) {
    var note = function (text) {
      var p = document.createElement("p");
      p.className = "rounded-lg bg-accent/15 px-4 py-3 text-sm font-semibold";
      p.textContent = text;
      return p;
    };
    var setSelect = function (text) {
      var sel = form.querySelector('select[name="productType"]');
      if (!sel || !text) return;
      Array.prototype.forEach.call(sel.options, function (o) { if (o.text === text) sel.value = o.value || o.text; });
    };
    var prod = REFS.product[params.get("product")], proj = REFS.project[params.get("project")], item = REFS.item[params.get("item")];
    var hidden;
    if (prod && (hidden = form.querySelector('input[name="refProduct"]'))) {
      hidden.value = prod[0]; hidden.before(note("المنتج: " + prod[0])); setSelect(prod[1]);
    }
    if (proj && (hidden = form.querySelector('input[name="refProject"]'))) {
      hidden.value = proj[0]; hidden.before(note("مرفق بالطلب: تنفيذ مشابه لـ «" + proj[0] + "»")); setSelect(proj[1]);
    }
    var items = form.querySelector('textarea[name="items"]');
    if (item && items && !items.value) items.value = item + " — الكمية: ";
  }

  document.querySelectorAll("main form").forEach(function (form) {
    prefill(form);
    form.querySelectorAll('input[name="kind"]').forEach(function (radio) {
      radio.addEventListener("change", function () {
        location.href = ROOT + (radio.value === "FACTORY" ? "contact/factory/#quote" : "contact/#quote");
      });
    });
    var fileInput = form.querySelector("input[type=file]");
    if (fileInput) {
      var box = fileInput.previousElementSibling;
      if (box && box.querySelector("span")) box.querySelector("span").textContent = "الصور والملفات تقدر تبعتها في نفس محادثة واتساب بعد الإرسال";
      fileInput.disabled = true;
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var factory = !!form.querySelector('input[name="kind"][value="FACTORY"]:checked');
      var required = factory ? ["factoryName", "contactName", "phone", "governorate"] : ["name", "phone", "area", "productType"];
      var missing = required.filter(function (n) { return !field(form, n); });
      var old = form.querySelector(".js-error"); if (old) old.remove();
      if (missing.length) {
        var err = document.createElement("p");
        err.className = "js-error rounded-lg bg-brand/10 px-4 py-3 font-semibold text-brand";
        err.setAttribute("role", "alert");
        err.textContent = "راجع البيانات المطلوبة (*).";
        form.querySelector("button[type=submit]").before(err);
        form.querySelector('[name="' + missing[0] + '"]').focus();
        return;
      }
      var lines = factory
        ? ["طلب تسعير توريد لمصنع", "اسم المصنع: " + field(form, "factoryName"), "المسؤول: " + field(form, "contactName"),
           "الموبايل: " + field(form, "phone"), "المحافظة: " + field(form, "governorate"), "الأصناف والكميات: " + field(form, "items")]
        : ["طلب عرض سعر تنفيذ", "الاسم: " + field(form, "name"), "الموبايل: " + field(form, "phone"), "المنطقة: " + field(form, "area"),
           "نوع المنتج: " + field(form, "productType"), "عدد الفتحات: " + field(form, "openings"), "المقاسات: " + field(form, "dimensions"),
           field(form, "refProduct") && "المنتج: " + field(form, "refProduct"), field(form, "refProject") && "تنفيذ مشابه لـ: " + field(form, "refProject")];
      lines.push(field(form, "notes") && "ملاحظات: " + field(form, "notes"));
      if (campaign()) lines.push("الحملة: " + campaign());
      window.open(waLink(lines.filter(function (l) { return l && !/: $/.test(l); }).join("\n")), "_blank");
      form.outerHTML = '<div class="card p-8 text-center" role="status"><p class="text-xl font-bold leading-9">تم فتح واتساب برسالة فيها طلبك. اضغط «إرسال» في واتساب، وفريق مزايا هيتواصل معاك لمراجعة التفاصيل وتجهيز عرض السعر.</p></div>';
    });
  });

  // Mobile menu
  var btn = document.querySelector('header button[aria-controls="mobile-nav"]');
  var nav = document.getElementById("mobile-nav");
  if (btn && nav) btn.addEventListener("click", function () {
    var open = nav.classList.toggle("hidden") === false;
    btn.setAttribute("aria-expanded", String(open));
  });

  // Smooth scroll for same-page anchors
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var el = document.getElementById(a.getAttribute("href").slice(1));
    if (el) { e.preventDefault(); el.scrollIntoView({ behavior: "smooth" }); history.replaceState(null, "", a.getAttribute("href")); }
  });
})();
