
"""Máy chủ web (Flask). Chạy thử:  python app.py   — Triển khai:  gunicorn app:app"""
import io
from flask import Flask, render_template, request, jsonify
import mohinh

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # tối đa 5 MB cho file tải lên
mohinh.khoi_dong()


def chua_san_sang():
    if mohinh.TRANG_THAI["loi"]:
        return jsonify(loi=mohinh.TRANG_THAI["loi"]), 500
    if not mohinh.TRANG_THAI["san_sang"]:
        return jsonify(loi="Mô hình đang được huấn luyện, vui lòng thử lại sau vài giây."), 503
    return None


@app.route("/")
def trang_chu():
    return render_template("index.html")


@app.route("/api/trang-thai")
def trang_thai():
    return jsonify(san_sang=mohinh.TRANG_THAI["san_sang"], loi=mohinh.TRANG_THAI["loi"])


@app.route("/api/thong-tin")
def thong_tin():
    loi = chua_san_sang()
    if loi:
        return loi
    return jsonify(schema=mohinh.schema(), danh_gia=mohinh._DATA["danh_gia"],
                   so_sv=mohinh._DATA["so_sv"], phan_bo=mohinh._DATA["phan_bo"])


@app.route("/api/du-doan", methods=["POST"])
def du_doan():
    loi = chua_san_sang()
    if loi:
        return loi
    return jsonify(mohinh.du_doan_mot(request.get_json(silent=True) or {}))


@app.route("/api/hang-loat", methods=["POST"])
def hang_loat():
    loi = chua_san_sang()
    if loi:
        return loi
    f = request.files.get("file")
    if f is None:
        return jsonify(loi="Chưa chọn file CSV."), 400
    try:
        df = mohinh.doc_csv(io.BytesIO(f.read()))
        if len(df) > 5000:
            return jsonify(loi="File tối đa 5000 dòng."), 400
        return jsonify(ket_qua=mohinh.du_doan_nhieu(df))
    except Exception as e:
        return jsonify(loi=str(e)), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
