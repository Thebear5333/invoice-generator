from flask import Flask, render_template_string, request
import datetime

app = Flask(__name__)

TRANSLATIONS = {
    "ar": {
        "title": "مولّد الفواتير الاحترافي",
        "subtitle": "أنشئ فواتير احترافية بثلاث لغات",
        "sender_info": "معلومات المرسل",
        "client_info": "معلومات العميل",
        "invoice_details": "تفاصيل الفاتورة",
        "items": "البنود",
        "company_name": "اسم الشركة / الشخص",
        "email": "البريد الإلكتروني",
        "phone": "الهاتف",
        "address": "العنوان",
        "client_name": "اسم العميل",
        "invoice_number": "رقم الفاتورة",
        "date": "التاريخ",
        "due_date": "تاريخ الاستحقاق",
        "currency": "العملة",
        "tax": "الضريبة %",
        "discount": "الخصم",
        "description": "الوصف",
        "qty": "الكمية",
        "price": "السعر",
        "total": "الإجمالي",
        "subtotal": "المجموع الفرعي",
        "notes": "ملاحظات",
        "notes_placeholder": "أي ملاحظات إضافية...",
        "generate": "إنشاء الفاتورة",
        "print": "طباعة / حفظ PDF",
        "invoice_word": "فاتورة",
        "from": "من",
        "to": "إلى",
        "footer": "شكراً لتعاملكم معنا",
        "new_invoice": "فاتورة جديدة",
    },
    "en": {
        "title": "Professional Invoice Generator",
        "subtitle": "Create professional invoices in 3 languages",
        "sender_info": "SENDER INFORMATION",
        "client_info": "CLIENT INFORMATION",
        "invoice_details": "INVOICE DETAILS",
        "items": "ITEMS",
        "company_name": "Company / Name",
        "email": "Email",
        "phone": "Phone",
        "address": "Address",
        "client_name": "Client Name",
        "invoice_number": "Invoice Number",
        "date": "Date",
        "due_date": "Due Date",
        "currency": "Currency",
        "tax": "Tax %",
        "discount": "Discount",
        "description": "Description",
        "qty": "Qty",
        "price": "Price",
        "total": "Total",
        "subtotal": "Subtotal",
        "notes": "Notes",
        "notes_placeholder": "Any additional notes...",
        "generate": "Generate Invoice",
        "print": "Print / Save PDF",
        "invoice_word": "INVOICE",
        "from": "FROM",
        "to": "TO",
        "footer": "Thank you for your business!",
        "new_invoice": "New Invoice",
    },
    "fr": {
        "title": "Générateur de Factures Pro",
        "subtitle": "Créez des factures en 3 langues",
        "sender_info": "INFORMATIONS EXPÉDITEUR",
        "client_info": "INFORMATIONS CLIENT",
        "invoice_details": "DÉTAILS DE LA FACTURE",
        "items": "ARTICLES",
        "company_name": "Société / Nom",
        "email": "Email",
        "phone": "Téléphone",
        "address": "Adresse",
        "client_name": "Nom du client",
        "invoice_number": "Numéro de facture",
        "date": "Date",
        "due_date": "Date d'échéance",
        "currency": "Devise",
        "tax": "Taxe %",
        "discount": "Remise",
        "description": "Description",
        "qty": "Qté",
        "price": "Prix",
        "total": "Total",
        "subtotal": "Sous-total",
        "notes": "Notes",
        "notes_placeholder": "Notes supplémentaires...",
        "generate": "Générer la facture",
        "print": "Imprimer / Sauvegarder PDF",
        "invoice_word": "FACTURE",
        "from": "DE",
        "to": "À",
        "footer": "Merci pour votre confiance!",
        "new_invoice": "Nouvelle facture",
    }
}

PAGE = """
<!DOCTYPE html>
<html dir="{{ 'rtl' if lang == 'ar' else 'ltr' }}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ t['title'] }}</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #111827;
            color: #f3f4f6;
            min-height: 100vh;
            padding: 20px;
        }
        .top-bar {
            max-width: 860px;
            margin: 0 auto 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 10px;
        }
        .logo { color: #f59e0b; font-size: 20px; font-weight: 800; letter-spacing: 1px; }
        .lang-bar { display: flex; gap: 8px; }
        .lang-btn {
            padding: 6px 16px;
            border-radius: 20px;
            border: 1px solid #f59e0b;
            background: transparent;
            color: #f59e0b;
            cursor: pointer;
            font-size: 12px;
            text-decoration: none;
            transition: all 0.3s;
        }
        .lang-btn.active { background: #f59e0b; color: #111827; font-weight: bold; }
        .card {
            background: #1f2937;
            border: 1px solid #374151;
            border-radius: 16px;
            padding: 28px;
            max-width: 860px;
            margin: 0 auto 20px;
        }
        .section-title {
            color: #f59e0b;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 3px;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .section-title::after { content: ''; flex: 1; height: 1px; background: #374151; }
        .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 20px; }
        .grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; margin-bottom: 20px; }
        .form-group { display: flex; flex-direction: column; gap: 5px; }
        label { font-size: 11px; color: #9ca3af; letter-spacing: 0.5px; }
        input, select, textarea {
            background: #111827;
            border: 1px solid #374151;
            border-radius: 8px;
            padding: 9px 12px;
            color: #f3f4f6;
            font-size: 13px;
            outline: none;
            width: 100%;
            transition: border-color 0.3s;
        }
        input:focus, select:focus, textarea:focus { border-color: #f59e0b; }
        select option { background: #1f2937; }
        .divider { margin: 20px 0; }
        .items-header {
            display: grid;
            grid-template-columns: 3fr 1fr 1.5fr 1.5fr;
            gap: 8px;
            padding: 8px 10px;
            background: #111827;
            border-radius: 8px;
            margin-bottom: 8px;
        }
        .items-header span { font-size: 11px; color: #6b7280; letter-spacing: 1px; }
        .item-row {
            display: grid;
            grid-template-columns: 3fr 1fr 1.5fr 1.5fr;
            gap: 8px;
            margin-bottom: 8px;
            align-items: center;
        }
        .item-row input { padding: 8px 10px; }
        .totals-box {
            background: #111827;
            border-radius: 10px;
            padding: 15px;
            margin-top: 15px;
        }
        .total-row {
            display: flex;
            justify-content: space-between;
            padding: 5px 0;
            font-size: 13px;
            color: #9ca3af;
            border-bottom: 1px solid #1f2937;
        }
        .total-final {
            display: flex;
            justify-content: space-between;
            padding: 10px 0 0;
            font-size: 18px;
            color: #f59e0b;
            font-weight: bold;
        }
        .btn-generate {
            background: linear-gradient(135deg, #f59e0b, #d97706);
            color: #111827;
            border: none;
            padding: 14px;
            border-radius: 10px;
            font-size: 15px;
            cursor: pointer;
            width: 100%;
            font-weight: bold;
            margin-top: 20px;
            letter-spacing: 1px;
            transition: opacity 0.3s;
        }
        .btn-generate:hover { opacity: 0.9; }

        /* Invoice Preview */
        .invoice-preview {
            background: white;
            color: #111;
            border-radius: 16px;
            padding: 40px;
            max-width: 860px;
            margin: 0 auto 20px;
            box-shadow: 0 25px 50px rgba(0,0,0,0.4);
        }
        .inv-top {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 3px solid #f59e0b;
        }
        .inv-title { font-size: 40px; font-weight: 900; color: #d97706; letter-spacing: 4px; }
        .inv-company { font-size: 13px; color: #666; margin-top: 4px; }
        .inv-meta { text-align: right; font-size: 13px; color: #555; line-height: 1.8; }
        .inv-meta strong { color: #111; }
        .inv-parties {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 25px;
            background: #fffbeb;
            padding: 18px;
            border-radius: 10px;
            border: 1px solid #fde68a;
        }
        .inv-party-label {
            font-size: 10px;
            color: #d97706;
            letter-spacing: 2px;
            font-weight: bold;
            margin-bottom: 8px;
        }
        .inv-party p { font-size: 13px; color: #374151; line-height: 1.7; }
        .inv-table { width: 100%; border-collapse: collapse; margin-bottom: 20px; border-radius: 10px; overflow: hidden; }
        .inv-table th { background: #d97706; color: white; padding: 12px 15px; font-size: 12px; letter-spacing: 1px; text-align: left; }
        .inv-table td { padding: 11px 15px; font-size: 13px; border-bottom: 1px solid #fef3c7; }
        .inv-table tr:nth-child(even) td { background: #fffbeb; }
        .inv-totals { display: flex; flex-direction: column; align-items: flex-end; gap: 5px; margin-bottom: 20px; }
        .inv-total-line { display: flex; gap: 30px; font-size: 13px; color: #6b7280; }
        .inv-total-grand { display: flex; gap: 30px; font-size: 18px; font-weight: bold; color: #d97706; background: #fffbeb; padding: 10px 15px; border-radius: 8px; border: 1px solid #fde68a; }
        .inv-notes { background: #fffbeb; border-left: 4px solid #f59e0b; padding: 12px 15px; font-size: 13px; color: #555; margin-bottom: 20px; border-radius: 0 8px 8px 0; }
        .inv-footer { text-align: center; color: #aaa; font-size: 12px; letter-spacing: 2px; padding-top: 15px; border-top: 1px solid #fde68a; }
        .print-btn {
            background: #d97706;
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 10px;
            font-size: 14px;
            cursor: pointer;
            display: block;
            margin: 0 auto 15px;
            letter-spacing: 1px;
        }
        .back-link { text-align: center; margin-bottom: 30px; }
        .back-link a { color: #f59e0b; font-size: 13px; text-decoration: none; }
        @media print {
            .print-btn, .back-link, .top-bar { display: none; }
            body { background: white; padding: 0; }
            .invoice-preview { box-shadow: none; margin: 0; border-radius: 0; }
        }
    </style>
</head>
<body>
    <div class="top-bar">
        <div class="logo">🧾 {{ t['title'] }}</div>
        <div class="lang-bar">
            <a href="?lang=ar" class="lang-btn {{ 'active' if lang == 'ar' else '' }}">🇸🇦 AR</a>
            <a href="?lang=en" class="lang-btn {{ 'active' if lang == 'en' else '' }}">🇬🇧 EN</a>
            <a href="?lang=fr" class="lang-btn {{ 'active' if lang == 'fr' else '' }}">🇫🇷 FR</a>
        </div>
    </div>

    {% if not invoice %}
    <div class="card">
        <form method="POST">
            <input type="hidden" name="lang" value="{{ lang }}">

            <div class="section-title">{{ t['sender_info'] }}</div>
            <div class="grid-2">
                <div class="form-group"><label>{{ t['company_name'] }}</label><input name="from_name" required></div>
                <div class="form-group"><label>{{ t['email'] }}</label><input name="from_email" type="email"></div>
                <div class="form-group"><label>{{ t['phone'] }}</label><input name="from_phone"></div>
                <div class="form-group"><label>{{ t['address'] }}</label><input name="from_address"></div>
            </div>

            <div class="divider"></div>
            <div class="section-title">{{ t['client_info'] }}</div>
            <div class="grid-2">
                <div class="form-group"><label>{{ t['client_name'] }}</label><input name="to_name" required></div>
                <div class="form-group"><label>{{ t['email'] }}</label><input name="to_email" type="email"></div>
                <div class="form-group"><label>{{ t['phone'] }}</label><input name="to_phone"></div>
                <div class="form-group"><label>{{ t['address'] }}</label><input name="to_address"></div>
            </div>

            <div class="divider"></div>
            <div class="section-title">{{ t['invoice_details'] }}</div>
            <div class="grid-3">
                <div class="form-group"><label>{{ t['invoice_number'] }}</label><input name="inv_number" value="INV-001"></div>
                <div class="form-group"><label>{{ t['date'] }}</label><input name="inv_date" type="date" value="{{ today }}"></div>
                <div class="form-group"><label>{{ t['due_date'] }}</label><input name="inv_due" type="date"></div>
                <div class="form-group">
                    <label>{{ t['currency'] }}</label>
                    <select name="currency">
                        <option value="DZD">DZD - دينار جزائري</option>
                        <option value="USD">USD - Dollar</option>
                        <option value="EUR">EUR - Euro</option>
                        <option value="MAD">MAD - Dirham</option>
                        <option value="TND">TND - Dinar</option>
                        <option value="SAR">SAR - ريال سعودي</option>
                        <option value="AED">AED - درهم إماراتي</option>
                    </select>
                </div>
                <div class="form-group"><label>{{ t['tax'] }}</label><input name="tax" type="number" value="0" min="0" max="100"></div>
                <div class="form-group"><label>{{ t['discount'] }}</label><input name="discount" type="number" value="0" min="0"></div>
            </div>

            <div class="divider"></div>
            <div class="section-title">{{ t['items'] }}</div>
            <div class="items-header">
                <span>{{ t['description'] }}</span>
                <span>{{ t['qty'] }}</span>
                <span>{{ t['price'] }}</span>
                <span>{{ t['total'] }}</span>
            </div>
            {% for i in range(5) %}
            <div class="item-row">
                <input name="desc_{{ i }}" placeholder="{{ t['description'] }}">
                <input name="qty_{{ i }}" type="number" value="1" min="0" id="qty_{{ i }}" oninput="calcRow({{ i }})">
                <input name="price_{{ i }}" type="number" value="0" min="0" id="price_{{ i }}" oninput="calcRow({{ i }})">
                <input name="rowtotal_{{ i }}" id="rowtotal_{{ i }}" readonly style="color:#f59e0b; font-weight:bold;">
            </div>
            {% endfor %}

            <div class="totals-box">
                <div class="total-row"><span>{{ t['subtotal'] }}</span><span id="subtotalDisplay">0.00</span></div>
                <div class="total-final"><span>{{ t['total'] }}</span><span id="totalDisplay">0.00</span></div>
            </div>

            <div class="divider"></div>
            <div class="form-group">
                <label>{{ t['notes'] }}</label>
                <textarea name="notes" rows="3" placeholder="{{ t['notes_placeholder'] }}"></textarea>
            </div>

            <button type="submit" class="btn-generate">🧾 {{ t['generate'] }}</button>
        </form>
    </div>

    {% else %}
    <button class="print-btn" onclick="window.print()">🖨️ {{ t['print'] }}</button>
    <div class="invoice-preview" dir="{{ 'rtl' if lang == 'ar' else 'ltr' }}">
        <div class="inv-top">
            <div>
                <div class="inv-title">{{ t['invoice_word'] }}</div>
                <div class="inv-company">{{ invoice.from_name }}</div>
            </div>
            <div class="inv-meta">
                <div><strong>{{ t['invoice_number'] }}:</strong> {{ invoice.inv_number }}</div>
                <div><strong>{{ t['date'] }}:</strong> {{ invoice.inv_date }}</div>
                {% if invoice.inv_due %}<div><strong>{{ t['due_date'] }}:</strong> {{ invoice.inv_due }}</div>{% endif %}
            </div>
        </div>

        <div class="inv-parties">
            <div>
                <div class="inv-party-label">{{ t['from'] }}</div>
                <p><strong>{{ invoice.from_name }}</strong></p>
                {% if invoice.from_email %}<p>{{ invoice.from_email }}</p>{% endif %}
                {% if invoice.from_phone %}<p>{{ invoice.from_phone }}</p>{% endif %}
                {% if invoice.from_address %}<p>{{ invoice.from_address }}</p>{% endif %}
            </div>
            <div>
                <div class="inv-party-label">{{ t['to'] }}</div>
                <p><strong>{{ invoice.to_name }}</strong></p>
                {% if invoice.to_email %}<p>{{ invoice.to_email }}</p>{% endif %}
                {% if invoice.to_phone %}<p>{{ invoice.to_phone }}</p>{% endif %}
                {% if invoice.to_address %}<p>{{ invoice.to_address }}</p>{% endif %}
            </div>
        </div>

        <table class="inv-table">
            <tr>
                <th>{{ t['description'] }}</th>
                <th>{{ t['qty'] }}</th>
                <th>{{ t['price'] }}</th>
                <th>{{ t['total'] }}</th>
            </tr>
            {% for item in invoice.items %}
            <tr>
                <td>{{ item.desc }}</td>
                <td>{{ item.qty }}</td>
                <td>{{ item.price }} {{ invoice.currency }}</td>
                <td>{{ item.total }} {{ invoice.currency }}</td>
            </tr>
            {% endfor %}
        </table>

        <div class="inv-totals">
            <div class="inv-total-line"><span>{{ t['subtotal'] }}:</span><span>{{ invoice.subtotal }} {{ invoice.currency }}</span></div>
            {% if invoice.discount > 0 %}<div class="inv-total-line"><span>{{ t['discount'] }}:</span><span>-{{ invoice.discount }} {{ invoice.currency }}</span></div>{% endif %}
            {% if invoice.tax > 0 %}<div class="inv-total-line"><span>{{ t['tax'] }} ({{ invoice.tax }}%):</span><span>{{ invoice.tax_amount }} {{ invoice.currency }}</span></div>{% endif %}
            <div class="inv-total-grand"><span>{{ t['total'] }}:</span><span>{{ invoice.total }} {{ invoice.currency }}</span></div>
        </div>

        {% if invoice.notes %}
        <div class="inv-notes"><strong>{{ t['notes'] }}:</strong> {{ invoice.notes }}</div>
        {% endif %}

        <div class="inv-footer">{{ t['footer'] }}</div>
    </div>
    <button class="print-btn" onclick="window.print()">🖨️ {{ t['print'] }}</button>
    <div class="back-link"><a href="?lang={{ lang }}">← {{ t['new_invoice'] }}</a></div>
    {% endif %}

    <script>
        function calcRow(i) {
            const qty = parseFloat(document.getElementById('qty_' + i).value) || 0;
            const price = parseFloat(document.getElementById('price_' + i).value) || 0;
            const total = qty * price;
            document.getElementById('rowtotal_' + i).value = total.toFixed(2);
            updateTotals();
        }
        function updateTotals() {
            let subtotal = 0;
            for (let i = 0; i < 5; i++) {
                subtotal += parseFloat(document.getElementById('rowtotal_' + i).value) || 0;
            }
            document.getElementById('subtotalDisplay').innerText = subtotal.toFixed(2);
            document.getElementById('totalDisplay').innerText = subtotal.toFixed(2);
        }
    </script>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    lang = request.args.get("lang", "ar")
    if lang not in TRANSLATIONS:
        lang = "ar"
    t = TRANSLATIONS[lang]
    today = datetime.date.today().strftime("%Y-%m-%d")
    invoice = None

    if request.method == "POST":
        lang = request.form.get("lang", "ar")
        t = TRANSLATIONS[lang]
        items = []
        subtotal = 0
        for i in range(5):
            desc = request.form.get(f"desc_{i}", "").strip()
            qty = float(request.form.get(f"qty_{i}", 0) or 0)
            price = float(request.form.get(f"price_{i}", 0) or 0)
            total = round(qty * price, 2)
            if desc:
                items.append({"desc": desc, "qty": qty, "price": price, "total": total})
                subtotal += total

        discount = float(request.form.get("discount", 0) or 0)
        tax = float(request.form.get("tax", 0) or 0)
        tax_amount = round((subtotal - discount) * tax / 100, 2)
        total = round(subtotal - discount + tax_amount, 2)

        invoice = {
            "from_name": request.form.get("from_name", ""),
            "from_email": request.form.get("from_email", ""),
            "from_phone": request.form.get("from_phone", ""),
            "from_address": request.form.get("from_address", ""),
            "to_name": request.form.get("to_name", ""),
            "to_email": request.form.get("to_email", ""),
            "to_phone": request.form.get("to_phone", ""),
            "to_address": request.form.get("to_address", ""),
            "inv_number": request.form.get("inv_number", "INV-001"),
            "inv_date": request.form.get("inv_date", today),
            "inv_due": request.form.get("inv_due", ""),
            "currency": request.form.get("currency", "DZD"),
            "items": items,
            "subtotal": round(subtotal, 2),
            "discount": discount,
            "tax": tax,
            "tax_amount": tax_amount,
            "total": total,
            "notes": request.form.get("notes", ""),
        }

    return render_template_string(PAGE, t=t, lang=lang, today=today, invoice=invoice)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
