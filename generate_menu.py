import pandas as pd
import re
import qrcode

# -------------------------
# CONFIGURATION
# -------------------------

EXCEL_FILE = "Menu.xlsx"   # your master menu file
OUTPUT_HTML = "menu.html"  # generated website file

# Your hosted URL (UPDATE THIS after hosting)
MENU_URL = "https://yourbakerywebsite.com/menu"

# -------------------------
# READ EXCEL
# -------------------------
sheet = pd.read_excel(EXCEL_FILE, sheet_name="Menu", header=None)

# Clean extra empty columns
sheet = sheet.dropna(how="all", axis=1)

# Detect table blocks (categories)
categories = {}
cols = sheet.shape[1]

i = 0
while i < cols:
    col = sheet.iloc[:, i]

    # category name
    category = str(col.iloc[0]).strip()
    items = []
    j = 1

    while j < len(col) and pd.notna(col.iloc[j]):
        item_name = str(sheet.iloc[j, i]).strip()
        price = str(sheet.iloc[j, i + 1]).strip()

        items.append((item_name, price))
        j += 1

    categories[category] = items
    i += 2  # skip name+price columns


# -------------------------
# HTML TEMPLATE
# -------------------------

html_header = """
<!DOCTYPE html>
<html>
<head>
<title>Bakery Menu</title>
<style>
    body {
        background: #f8f1e7;
        font-family: Arial, sans-serif;
        padding: 20px;
    }
    h1 {
        text-align: center;
        color: #5a3e2b;
        font-size: 40px;
    }
    h2 {
        color: #7a553a;
        border-bottom: 2px solid #d2b48c;
        padding-bottom: 5px;
    }
    .menu-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
        gap: 20px;
    }
    .item-card {
        background: #fff7f0;
        border-radius: 20px;
        padding: 10px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    .item-card img {
        width: 100%;
        height: 150px;
        border-radius: 15px;
        object-fit: cover;
    }
    .price {
        font-size: 20px;
        color: #6b3e2e;
        font-weight: bold;
    }
</style>
</head>
<body>
<h1>Bakery Menu</h1>
"""

html_footer = """
</body>
</html>
"""

html_body = ""

# Build HTML for each category
for category, items in categories.items():
    html_body += f"<h2>{category}</h2><div class='menu-grid'>"

    for item, price in items:
        # Unsplash image search
        query = re.sub(r"[^A-Za-z0-9]+", "-", item.lower())

        image_url = f"https://source.unsplash.com/800x600/?{query}"

        html_body += f"""
        <div class="item-card">
            <img src="{image_url}">
            <h3>{item}</h3>
            <p class="price">₹{price}</p>
        </div>
        """

    html_body += "</div><br>"

# Write final HTML file
with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_header + html_body + html_footer)

print("Menu HTML generated:", OUTPUT_HTML)

# -------------------------
# CREATE QR CODE
# -------------------------
qr = qrcode.make(MENU_URL)
qr.save("qrcode_menu.png")

print("QR Code saved as qrcode_menu.png")
