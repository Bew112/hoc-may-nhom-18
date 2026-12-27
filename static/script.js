"use strict";

const $ = (id) => document.getElementById(id);
let ketQuaHangLoat = [];

function tao(tag, lop, chu) {
  const e = document.createElement(tag);
  if (lop) e.className = lop;
  if (chu !== undefined) e.textContent = chu;
  return e;
}
const phanTram = (x) => (x * 100).toFixed(1).replace(".", ",") + "%";
const so4 = (x) => String(x).replace(".", ",");
const lopMuc = (m) => "muc-" + m.split(" ")[0];

function baoLoi(chu) {
  const t = $("thong-bao");
  t.textContent = chu;
  t.hidden = !chu;
}


async function taiThongTin(lanThu = 0) {
  try {
    const r = await fetch("/api/thong-tin");
    const d = await r.json();
    if (r.status === 503 && lanThu < 60) {
      baoLoi("Máy chủ đang huấn luyện mô hình, vui lòng chờ vài giây...");
      setTimeout(() => taiThongTin(lanThu + 1), 3000);
      return;
    }
    if (!r.ok) { baoLoi(d.loi || "Có lỗi xảy ra."); return; }
    baoLoi("");
    dungForm(d.schema);
    dungDanhGia(d);
  } catch (e) {
    baoLoi("Không kết nối được máy chủ.");
  }
}

function taoO(o) {
  const wrap = tao("div", "o");
  const lb = tao("label", "", o.ten);
  lb.htmlFor = "f_" + o.cot;
  wrap.appendChild(lb);
  let inp;
  if (o.kieu === "nhi_phan") {
    inp = document.createElement("select");
    for (const [gt, nhan] of Object.entries(o.nhan).sort((a, b) => b[0] - a[0])) {
      const op = tao("option", "", nhan);
      op.value = gt;
      if (Number(gt) === o.mac_dinh) op.selected = true;
      inp.appendChild(op);
    }
  } else {
    inp = document.createElement("input");
    inp.type = "number";
    inp.min = o.min; inp.max = o.max; inp.step = o.buoc;
    inp.value = o.mac_dinh;
  }
  inp.id = "f_" + o.cot;
  inp.name = o.cot;
  wrap.appendChild(inp);
  return wrap;
}

function dungForm(schema) {
  $("o-chinh").replaceChildren();
  $("o-nang-cao").replaceChildren();
  for (const o of schema) (o.chinh ? $("o-chinh") : $("o-nang-cao")).appendChild(taoO(o));
}


function dongThanh(ten, giaTri, mau) {
  const d = tao("div", "dong-thanh");
  d.appendChild(tao("span", "", ten));
  const ng = tao("div", "thanh-ngoai");
  const tr = tao("div", "thanh-trong");
  tr.style.width = Math.max(0, Math.min(100, giaTri * 100)) + "%";
  tr.style.background = mau;
  ng.appendChild(tr);
  d.appendChild(ng);
  d.appendChild(tao("span", "so", phanTram(giaTri)));
  return d;
}

function hienKetQua(k) {
  const box = $("ket-qua");
  box.replaceChildren();
  box.appendChild(tao("p", "phu", "Xác suất bỏ học"));
  const xs = tao("div", "xs-lon", phanTram(k.xac_suat_bo_hoc));
  box.appendChild(xs);
  box.appendChild(tao("span", "nhan-muc " + lopMuc(k.muc), "Mức cảnh báo: " + k.muc));
  const mauMuc = { "Thấp": "#1F7A7A", "Trung bình": "#D9A400", "Cao": "#B8481A" }[k.muc];
  const ng = tao("div", "thanh-ngoai");
  const tr = tao("div", "thanh-trong");
  tr.style.width = k.xac_suat_bo_hoc * 100 + "%";
  tr.style.background = mauMuc;
  ng.appendChild(tr);
  box.appendChild(ng);

  box.appendChild(tao("h4", "", "Dự đoán kết quả: " + k.du_doan));
  const mauNhan = { "Bỏ học": "#B8481A", "Đang học": "#0F2A43", "Tốt nghiệp": "#1F7A7A" };
  for (const [ten, v] of Object.entries(k.xac_suat_3_lop)) box.appendChild(dongThanh(ten, v, mauNhan[ten]));

  box.appendChild(tao("h4", "", "Nguyên nhân chính"));
  box.appendChild(tao("div", "nguyen-nhan", k.nguyen_nhan));
  const tieuDe = tao("p", "phu", "Mức giảm xác suất bỏ học khi thay nhóm bằng giá trị trung vị:");
  tieuDe.style.marginTop = "10px";
  box.appendChild(tieuDe);
  const sap = Object.entries(k.giam_theo_nhom).sort((a, b) => b[1] - a[1]);
  for (const [ten, v] of sap) box.appendChild(dongThanh(ten, Math.max(0, v), "#E8743B"));
}

$("form-du-doan").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const nut = $("nut-du-doan");
  nut.disabled = true;
  const body = {};
  for (const el of document.querySelectorAll("#form-du-doan input, #form-du-doan select")) {
    body[el.name] = el.value === "" ? null : Number(el.value);
  }
  try {
    const r = await fetch("/api/du-doan", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
    });
    const d = await r.json();
    if (!r.ok) { baoLoi(d.loi || "Có lỗi xảy ra."); } else { baoLoi(""); hienKetQua(d); }
  } catch (e) {
    baoLoi("Không kết nối được máy chủ.");
  }
  nut.disabled = false;
});


$("nut-hang-loat").addEventListener("click", async () => {
  const f = $("file-csv").files[0];
  if (!f) { baoLoi("Hãy chọn file CSV trước."); return; }
  const nut = $("nut-hang-loat");
  nut.disabled = true;
  const fd = new FormData();
  fd.append("file", f);
  try {
    const r = await fetch("/api/hang-loat", { method: "POST", body: fd });
    const d = await r.json();
    if (!r.ok) { baoLoi(d.loi || "Có lỗi xảy ra."); nut.disabled = false; return; }
    baoLoi("");
    ketQuaHangLoat = d.ket_qua;
    hienBang(d.ket_qua);
  } catch (e) {
    baoLoi("Không kết nối được máy chủ.");
  }
  nut.disabled = false;
});

function hienBang(hang) {
  const dem = { "Cao": 0, "Trung bình": 0, "Thấp": 0 };
  hang.forEach((h) => dem[h.muc]++);
  const tt = $("tom-tat-hl");
  tt.replaceChildren();
  const mau = { "Cao": "#B8481A", "Trung bình": "#8A6A00", "Thấp": "#1F7A7A" };
  for (const m of ["Cao", "Trung bình", "Thấp"]) {
    const e = tao("div", "the-nho", m + ": " + dem[m] + " sinh viên");
    e.style.background = mau[m];
    tt.appendChild(e);
  }
  const bang = $("bang-hl");
  bang.replaceChildren();
  const th = tao("tr");
  ["STT", "Xác suất bỏ học", "Mức cảnh báo", "Nguyên nhân chính", "Dự đoán kết quả"].forEach((t) => th.appendChild(tao("th", "", t)));
  bang.appendChild(th);
  for (const h of hang.slice(0, 500)) {
    const tr = tao("tr");
    [h.stt, phanTram(h.xac_suat), h.muc, h.nguyen_nhan, h.du_doan].forEach((v) => tr.appendChild(tao("td", "", String(v))));
    bang.appendChild(tr);
  }
  bang.hidden = false;
  $("nut-tai-ve").hidden = false;
}

$("nut-tai-ve").addEventListener("click", () => {
  const dong = ["STT,Xác suất bỏ học,Mức cảnh báo,Nguyên nhân chính,Dự đoán kết quả"];
  ketQuaHangLoat.forEach((h) => dong.push([h.stt, h.xac_suat, h.muc, h.nguyen_nhan, h.du_doan].join(",")));
  const blob = new Blob(["\ufeff" + dong.join("\n")], { type: "text/csv;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "ket_qua_canh_bao.csv";
  a.click();
  URL.revokeObjectURL(a.href);
});

// ---------- Đánh giá mô hình ----------
function dungDanhGia(d) {
  const g = d.danh_gia;
  $("chu-thich-dg").textContent =
    `Mô hình Rừng ngẫu nhiên, huấn luyện ${g.so_train} sinh viên, kiểm tra ${g.so_test} sinh viên. ` +
    "Các chỉ số được lấy theo kết quả đã công bố trong slide.";
  const cs = $("chi-so");
  cs.replaceChildren();
  [["Độ chính xác (3 lớp)", g.acc3], ["F1-macro (3 lớp)", g.f1_3],
   ["AUC (bỏ học)", g.auc2], ["F1 (bỏ học)", g.f1_2],
   ["Recall lớp Bỏ học", g.recall2]].forEach(([ten, v]) => {
    const the = tao("div", "the chi-so");
    the.appendChild(tao("div", "so-lon", so4(v)));
    the.appendChild(tao("div", "ten", ten));
    cs.appendChild(the);
  });

  const mt = tao("div", "ma-tran");
  mt.appendChild(tao("div"));
  g.nhan.forEach((n) => mt.appendChild(tao("div", "tieu-de", "Dự đoán " + n)));
  g.ma_tran.forEach((hang, i) => {
    mt.appendChild(tao("div", "", "Thực tế " + g.nhan[i]));
    hang.forEach((v, j) => mt.appendChild(tao("div", "o-so" + (i === j ? " cheo" : ""), String(v))));
  });
  $("ma-tran").replaceChildren(mt);

  const top = $("top-tt");
  top.replaceChildren();
  const max = g.top[0].gia_tri || 1;
  g.top.forEach((t) => {
    const d1 = tao("div", "dong-thanh");
    d1.style.gridTemplateColumns = "200px 1fr 56px";
    d1.appendChild(tao("span", "", t.ten));
    const ng = tao("div", "thanh-ngoai");
    const tr = tao("div", "thanh-trong");
    tr.style.width = (t.gia_tri / max) * 100 + "%";
    tr.style.background = "#1F7A7A";
    ng.appendChild(tr);
    d1.appendChild(ng);
    d1.appendChild(tao("span", "so", so4(t.gia_tri.toFixed(3))));
    top.appendChild(d1);
  });

  const pb = $("phan-bo");
  pb.replaceChildren();
  const tong = Object.values(d.phan_bo).reduce((a, b) => a + b, 0);
  const mauNhan = { "Bỏ học": "#B8481A", "Đang học": "#0F2A43", "Tốt nghiệp": "#1F7A7A" };
  for (const [ten, v] of Object.entries(d.phan_bo)) {
    const d1 = tao("div", "dong-thanh");
    d1.style.gridTemplateColumns = "150px 1fr 140px";
    d1.appendChild(tao("span", "", ten));
    const ng = tao("div", "thanh-ngoai");
    const tr = tao("div", "thanh-trong");
    tr.style.width = (v / tong) * 100 + "%";
    tr.style.background = mauNhan[ten] || "#1F7A7A";
    ng.appendChild(tr);
    d1.appendChild(ng);
    d1.appendChild(tao("span", "so", v + " (" + phanTram(v / tong) + ")"));
    pb.appendChild(d1);
  }
}

taiThongTin();
