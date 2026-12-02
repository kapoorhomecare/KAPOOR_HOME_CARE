import subprocess, shutil

svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">
  <rect width="600" height="600" fill="#000000"/>
  <circle cx="300" cy="300" r="268" fill="#ffffff" stroke="#0a2463" stroke-width="24"/>
  <text x="300" y="155" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="68" font-weight="900" fill="#0a2463">KAPOOR</text>
  <text x="300" y="218" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="52" font-weight="900" fill="#d91e2a">HOME CARE</text>
  <path d="M165 305 L300 225 L435 305 L415 330 L300 260 L185 330 Z" fill="#0a2463"/>
  <path d="M205 305 L205 395 L235 395 L235 322 Z" fill="#0a2463"/>
  <path d="M395 305 L395 395 L365 395 L365 322 Z" fill="#0a2463"/>
  <path d="M300 435 C235 390 215 330 250 302 C272 285 294 298 300 315 C306 298 328 285 350 302 C385 330 365 390 300 435 Z" fill="#d91e2a"/>
  <polyline points="235,355 270,355 282,322 296,388 310,338 322,362 365,362" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M180 390 C180 445 235 475 295 475 L295 452 C250 452 208 430 205 390 Z" fill="#008080"/>
  <path d="M420 390 C420 445 365 475 305 475 L305 452 C350 452 392 430 395 390 Z" fill="#008080"/>
  <text x="300" y="515" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="18" font-weight="800" fill="#1e293b" letter-spacing="1">PROFESSIONAL HOME</text>
  <text x="300" y="538" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="18" font-weight="800" fill="#1e293b" letter-spacing="1">HEALTHCARE SERVICES</text>
</svg>'''

with open("/tmp/khc_logo.svg", "w") as f:
    f.write(svg)

for cmd in [
    ["rsvg-convert", "-w", "600", "-h", "600", "/tmp/khc_logo.svg", "-o", "logo.png"],
    ["inkscape", "/tmp/khc_logo.svg", "--export-type=png", "--export-filename=logo.png", "-w", "600"],
    ["magick", "/tmp/khc_logo.svg", "-resize", "600x600", "logo.png"],
    ["convert", "/tmp/khc_logo.svg", "-resize", "600x600", "logo.png"],
]:
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("Rendered PNG with:", cmd[0])
        break
    except Exception:
        pass
else:
    shutil.copyfile("/tmp/khc_logo.svg", "logo.svg")
    print("Saved SVG fallback: logo.svg")
