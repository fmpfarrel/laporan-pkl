from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from ..models import User, Transkrip, Summarize, Modul
from .. import db

transkrip_bp = Blueprint('transkrip', __name__)

# ============================
# LIST TRANSKRIP (JSON)
# ============================
@transkrip_bp.route('/list-transkrip')
def list_transkrip():
    # 1. Cek apakah user sudah login
    if 'user_id' not in session:
        return jsonify({"transkrip": [], "error": "Unauthorized"}), 401
    
    user_id = session['user_id']

    # 2. Filter query berdasarkan user_id pemilik
    transkrip_list = Transkrip.query.filter_by(user_id=user_id).order_by(Transkrip.created_at.desc()).all()

    data = []
    for t in transkrip_list:
        # Buat preview text pendek untuk ditampilkan di list
        # Pastikan atribut modelnya sesuai (misal 'teks' atau 'text')
        teks_isi = t.teks if hasattr(t, 'teks') and t.teks else ""
        preview = teks_isi[:100] + "..." if len(teks_isi) > 100 else teks_isi

        data.append({
            "id": t.id,
            "name": t.name if hasattr(t, 'name') and t.name else f"Transkrip #{t.id}",
        })

    return jsonify({"transkrip": data})