import os
from PIL import Image, ImageDraw, ImageFont

def main():
    w, h = 600, 160
    img = Image.new('RGB', (w, h), color='#FFFFFF')
    draw = ImageDraw.Draw(img)

    # Background subtle border
    draw.rectangle([(0, 0), (w-1, h-1)], fill='#FFFFFF', outline='#E5E7EB', width=2)

    # Red Icon Badge on the left
    badge_box = [(20, 20), (140, 140)]
    draw.rounded_rectangle(badge_box, radius=24, fill='#D62828', outline='#B71C1C', width=2)

    # Shadow polygon for train nose
    draw.polygon([(40, 115), (70, 45), (90, 45), (120, 115)], fill='#B71C1C')
    # Train nose
    draw.polygon([(80, 40), (62, 95), (98, 95)], fill='#FFFFFF')
    # Train windshield
    draw.polygon([(80, 52), (68, 80), (92, 80)], fill='#242424')
    # Headlights
    draw.ellipse([(67, 85), (75, 93)], fill='#FFE066')
    draw.ellipse([(85, 85), (93, 93)], fill='#FFE066')
    # Rails below
    draw.line([(35, 110), (125, 110)], fill='#FFFFFF', width=3)
    draw.line([(30, 120), (130, 120)], fill='#FFFFFF', width=3)

    try:
        font_large = ImageFont.truetype('arialbd.ttf', 56)
        font_sub = ImageFont.truetype('arialbd.ttf', 13)
    except Exception:
        font_large = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    draw.text((165, 34), 'RAILORA', fill='#D62828', font=font_large)

    # Subtitle pill badge
    draw.rounded_rectangle([(165, 100), (490, 128)], radius=6, fill='#FEE2E2')
    draw.text((176, 105), 'EVERY JOURNEY HAS ANOTHER WAY', fill='#B71C1C', font=font_sub)

    logo_pub = r'C:\Users\ashis\.gemini\antigravity\scratch\railora\frontend\public'
    os.makedirs(logo_pub, exist_ok=True)
    png_path = os.path.join(logo_pub, 'railora-logo.png')
    jpg_path = os.path.join(logo_pub, 'railora-logo.jpg')

    img.save(png_path, 'PNG', quality=95)
    img.save(jpg_path, 'JPEG', quality=95)

    svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 160" width="600" height="160">
  <rect width="100%" height="100%" fill="#FFFFFF" rx="16" stroke="#E5E7EB" stroke-width="2"/>
  <g transform="translate(20, 20)">
    <rect width="120" height="120" rx="24" fill="#D62828" stroke="#B71C1C" stroke-width="2"/>
    <polygon points="40,105 70,35 90,35 120,105" fill="#B71C1C" opacity="0.5"/>
    <path d="M80,30 Q92,60 96,95 L64,95 Q68,60 80,30 Z" fill="#FFFFFF"/>
    <path d="M80,42 Q88,58 90,75 L70,75 Q72,58 80,42 Z" fill="#242424"/>
    <circle cx="71" cy="86" r="4" fill="#FFE066"/>
    <circle cx="89" cy="86" r="4" fill="#FFE066"/>
    <line x1="25" y1="105" x2="135" y2="105" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
    <line x1="15" y1="113" x2="145" y2="113" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
  </g>
  <text x="165" y="82" font-family="'Inter', -apple-system, system-ui, sans-serif" font-weight="900" font-size="56" fill="#D62828" letter-spacing="-1.5">RAILORA</text>
  <rect x="165" y="98" width="345" height="28" rx="6" fill="#FEE2E2"/>
  <text x="177" y="117" font-family="'Inter', -apple-system, system-ui, sans-serif" font-weight="800" font-size="13" fill="#B71C1C" letter-spacing="0.8">EVERY JOURNEY HAS ANOTHER WAY</text>
</svg>"""

    svg_path = os.path.join(logo_pub, 'railora-logo.svg')
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_content)

    print("Success: Generated png, jpg, and svg at:", logo_pub)

if __name__ == '__main__':
    main()
