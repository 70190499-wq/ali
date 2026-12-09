import colorsys
import os

from catalog import PRODUCTS


ROOT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(ROOT_PATH, "frontend", "assets", "products")
LOOKBOOK_PATH = os.path.join(ROOT_PATH, "frontend", "assets", "lookbook")
PALETTE = [
    ("#164b59", "#e8bb64"),
    ("#6b283f", "#e9c19a"),
    ("#223d77", "#d8ae5b"),
    ("#80502d", "#edd4aa"),
    ("#23634e", "#e2b960"),
    ("#563970", "#e2b2a1"),
    ("#9b5137", "#e6c876"),
    ("#254864", "#d9b17a"),
    ("#673449", "#dab976"),
    ("#445c37", "#e4ca91"),
    ("#ae6637", "#f1d7ad"),
    ("#293f68", "#c9a85d"),
    ("#744134", "#dfb781"),
    ("#416c71", "#efd2a3"),
    ("#352d50", "#d4b264"),
    ("#6c6341", "#ebd5b2"),
    ("#9a5845", "#e9cba1"),
    ("#526447", "#d5bc79"),
    ("#3d547a", "#d9b887"),
    ("#774c73", "#e4c296"),
    ("#286276", "#e3c36f"),
    ("#7b373c", "#e9c89b"),
    ("#526b5c", "#e1bf83"),
    ("#b5aa91", "#a64b35"),
    ("#394253", "#d6ac57"),
    ("#765b42", "#e2b9a2"),
    ("#6a5660", "#d2b37a"),
    ("#364f47", "#c9a55d"),
]


def palette_for(index):
    color, accent = PALETTE[index % len(PALETTE)]
    edition = index // len(PALETTE)
    if not edition:
        return color, accent

    def shift(hex_color, amount):
        red, green, blue = (
            int(hex_color[offset:offset + 2], 16) / 255
            for offset in (1, 3, 5)
        )
        hue, lightness, saturation = colorsys.rgb_to_hls(red, green, blue)
        red, green, blue = colorsys.hls_to_rgb(
            (hue + amount) % 1,
            min(0.82, lightness + 0.045 * edition),
            min(0.82, max(0.42, saturation * 1.08)),
        )
        return "#{:02x}{:02x}{:02x}".format(
            round(red * 255), round(green * 255), round(blue * 255)
        )

    return shift(color, 0.085 * edition), shift(accent, 0.12 * edition)


def garment_art(kind, color, accent, index):
    shade = f"url(#cloth-{index})"
    if kind in {"tunic", "embroidered-tunic", "ceremonial-tunic"}:
        body = (
            "M280 192 L230 210 L182 243 L130 444 L201 476 L234 379 "
            "L238 690 Q350 712 462 690 L466 379 L499 476 L570 444 "
            "L518 243 L470 210 L420 192 L381 225 L350 256 L319 225 Z"
        )
        if kind == "ceremonial-tunic":
            details = f"""
              <path d="M337 251 L363 251 L363 412 L337 412 Z" fill="{accent}" opacity=".72"/>
              <path d="M345 258 L355 258 L355 404 L345 404 Z" fill="{color}" opacity=".58"/>
              <path d="M350 270 L350 397" stroke="#f8f2e7" stroke-width="2" opacity=".8"/>
              <path d="M276 285 Q350 305 424 285 M270 326 Q350 346 430 326 M264 367 Q350 387 436 367"
                fill="none" stroke="{accent}" stroke-width="2" opacity=".65"/>
            """
        elif kind == "embroidered-tunic":
            details = f"""
              <path d="M337 250 L363 250 L363 403 L337 403 Z" fill="{accent}" opacity=".75"/>
              <path d="M280 293 L310 308 L284 327 L311 344 L280 361 M420 293 L390 308 L416 327 L389 344 L420 361"
                fill="none" stroke="{accent}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M350 271 L350 394" stroke="#f8f2e7" stroke-width="2" opacity=".7"/>
              <path d="M247 652 Q350 670 453 652" fill="none" stroke="{accent}" stroke-width="2" opacity=".7"/>
            """
        else:
            details = f"""
              <path d="M338 250 L362 250 L362 405 L338 405 Z" fill="{accent}" opacity=".7"/>
              <path d="M350 265 L350 397" stroke="#f8f2e7" stroke-width="2" opacity=".72"/>
              <path d="M260 648 Q350 660 440 648" fill="none" stroke="{accent}" stroke-width="2" opacity=".55"/>
            """
        if kind != "tunic":
            details += f"""
              <path d="M242 254 Q350 277 458 254 M226 306 Q350 329 474 306 M211 361 Q350 384 489 361"
                fill="none" stroke="{accent}" stroke-width="1.5" opacity=".28"/>
            """
        return f"""
          <path d="{body}" fill="{shade}" stroke="#fff9ef" stroke-opacity=".5" stroke-width="2"/>
          <path d="M319 225 L350 256 L381 225 L367 218 L350 235 L333 218 Z" fill="{accent}"/>
          {details}
          <path d="M235 379 L201 476 M465 379 L499 476" fill="none" stroke="#fff8eb" stroke-width="2" opacity=".48"/>
        """

    if kind in {"waistcoat", "embroidered-waistcoat"}:
        return f"""
          <path d="M295 206 L245 228 L211 320 L248 363 L258 676
                   Q350 698 442 676 L452 363 L489 320 L455 228 L405 206
                   L350 294 Z" fill="{shade}" stroke="#fff9ef" stroke-opacity=".55" stroke-width="2"/>
          <path d="M295 206 L350 294 L405 206 L380 221 L350 272 L320 221 Z" fill="{accent}" opacity=".88"/>
          <path d="M350 297 L350 656" stroke="#f8f1e4" stroke-width="2" opacity=".8"/>
          <circle cx="350" cy="370" r="4" fill="{accent}"/>
          <circle cx="350" cy="419" r="4" fill="{accent}"/>
          <circle cx="350" cy="468" r="4" fill="{accent}"/>
          <circle cx="350" cy="517" r="4" fill="{accent}"/>
          <path d="M279 505 L322 505 M378 505 L421 505" stroke="{accent}" stroke-width="4" opacity=".75"/>
          {"<path d='M274 315 L310 350 L278 376 M426 315 L390 350 L422 376 M290 419 L315 443 M410 419 L385 443' fill='none' stroke='" + accent + "' stroke-width='3' opacity='.72'/>" if kind == "embroidered-waistcoat" else ""}
        """

    if kind in {"bandhgala", "double-breasted-blazer", "dinner-jacket", "overcoat"}:
        coat_bottom = 716 if kind == "overcoat" else 678
        return f"""
          <path d="M286 197 L227 220 L178 262 L130 445 L200 475 L236 377
                   L243 {coat_bottom} L457 {coat_bottom} L464 377 L500 475
                   L570 445 L522 262 L473 220 L414 197 L382 221 L350 272
                   L318 221 Z" fill="{shade}" stroke="#fff9ef" stroke-opacity=".55" stroke-width="2"/>
          <path d="M318 221 L350 272 L350 {coat_bottom - 7} L286 338 L329 373 L350 318
                   L382 221 L350 272 Z" fill="{accent}" opacity=".86"/>
          <path d="M382 221 L350 272 L350 {coat_bottom - 7} L414 338 L371 373 L350 318
                   L318 221 Z" fill="{color}"/>
          <path d="M350 318 L350 {coat_bottom - 12}" stroke="#fff6e8" stroke-width="1.5" opacity=".6"/>
          {"<path d='M334 311 L366 311 M334 362 L366 362 M334 413 L366 413' stroke='#e5c992' stroke-width='3'/>" if kind == "double-breasted-blazer" else ""}
          <path d="M260 431 L313 431 M387 431 L440 431" stroke="{accent}" stroke-width="3" opacity=".8"/>
          <path d="M236 377 L200 475 M464 377 L500 475" fill="none" stroke="#fff8eb" stroke-width="2" opacity=".5"/>
        """

    if kind in {"tailored-trousers", "chinos", "cargo-trousers", "denim-jeans"}:
        seam = "#f0e4d1" if kind == "denim-jeans" else accent
        cargo = (
            f"<path d='M244 390 L290 390 L290 458 L244 458 Z M410 390 L456 390 L456 458 L410 458 Z' fill='{accent}' opacity='.7' stroke='{seam}' stroke-width='2'/>"
            if kind == "cargo-trousers" else ""
        )
        return f"""
          <path d="M242 222 L458 222 L444 416 L415 696 L351 696 L340 430
                   L328 696 L264 696 L235 416 Z" fill="{shade}" stroke="#fff9ef" stroke-opacity=".52" stroke-width="2"/>
          <path d="M236 263 L455 263 L450 305 L239 305 Z" fill="{accent}" opacity=".88"/>
          <path d="M350 305 L350 428" stroke="{seam}" stroke-width="3" opacity=".8"/>
          <path d="M264 320 L281 402 M435 320 L419 402 M270 612 L320 612 M381 612 L429 612" fill="none" stroke="{seam}" stroke-width="2" opacity=".6"/>
          {cargo}
        """

    if kind in {"dress-shirt", "overshirt", "polo"}:
        collar = (
            f"<path d='M315 207 L350 236 L385 207 L373 257 L350 273 L327 257 Z' fill='{accent}'/>"
            if kind == "polo" else
            f"<path d='M310 201 L350 233 L390 201 L379 247 L350 266 L321 247 Z' fill='{accent}'/>"
        )
        pocket = f"<path d='M403 346 L447 346 L447 398 L403 398 Z' fill='none' stroke='{accent}' stroke-width='2'/>"
        return f"""
          <path d="M292 198 L242 220 L202 250 L156 430 L214 452 L248 365
                   L250 682 L450 682 L452 365 L486 452 L544 430 L498 250
                   L458 220 L408 198 L382 224 L350 252 L318 224 Z"
                fill="{shade}" stroke="#fff9ef" stroke-opacity=".55" stroke-width="2"/>
          {collar}
          <path d="M350 266 L350 663" stroke="{accent}" stroke-width="3" opacity=".85"/>
          <path d="M350 272 L393 300 L371 341 L393 385 L369 430 L391 476 L369 520"
                fill="{color}" opacity=".62"/>
          {pocket}
          <path d="M248 365 L214 452 M452 365 L486 452" fill="none" stroke="#fff8eb" stroke-width="2" opacity=".5"/>
        """

    if kind in {"crew-tee", "turtleneck", "hoodie", "sweatshirt"}:
        hoodie = kind == "hoodie"
        neck = (
            f"<path d='M303 212 Q350 145 397 212 L385 278 L315 278 Z' fill='{color}' stroke='{accent}' stroke-width='3'/>"
            if hoodie else
            f"<path d='M318 204 Q350 246 382 204 L372 254 Q350 275 328 254 Z' fill='{accent}'/>"
        )
        return f"""
          <path d="M286 202 L231 224 L196 253 L146 425 L209 453 L246 367
                   L251 681 L449 681 L454 367 L491 453 L554 425 L504 253
                   L469 224 L414 202 L382 228 L350 255 L318 228 Z"
                fill="{shade}" stroke="#fff9ef" stroke-opacity=".55" stroke-width="2"/>
          {neck}
          <path d="M251 651 Q350 663 449 651 M213 430 L246 367 M487 430 L454 367"
                fill="none" stroke="{accent}" stroke-width="3" opacity=".78"/>
          {"<path d='M316 278 Q350 305 384 278 L379 401 Q350 422 321 401 Z' fill='none' stroke='" + accent + "' stroke-width='3'/>" if hoodie else ""}
          {"<path d='M317 280 L383 280 L378 347 L322 347 Z' fill='none' stroke='" + accent + "' stroke-width='3'/>" if kind == "crew-tee" else ""}
        """

    if kind in {"sneakers", "loafers"}:
        return f"""
          <path d="M176 501 Q216 482 263 489 L331 549 L442 577 Q502 593 529 630
                   L545 660 Q518 691 464 691 L178 691 Q147 676 155 637 Z"
                fill="{shade}" stroke="#fff9ef" stroke-opacity=".7" stroke-width="3"/>
          <path d="M155 637 Q270 661 390 643 Q474 629 537 644 L546 665
                   Q520 693 464 693 L178 693 Q145 678 155 637 Z" fill="#ece6d8"/>
          <path d="M178 615 Q295 634 403 611 Q480 594 521 625" fill="none" stroke="{accent}" stroke-width="8" opacity=".9"/>
          {"<path d='M273 530 L340 571 M295 518 L359 560 M315 512 L377 554' stroke='#efe8da' stroke-width='7' stroke-linecap='round'/>" if kind == "sneakers" else "<path d='M264 508 Q330 559 412 578 L403 603 Q331 588 263 536 Z' fill='" + accent + "' opacity='.82'/>"}
          <path d="M182 648 L500 648" stroke="#cec4b2" stroke-width="2"/>
        """

    if kind == "fragrance":
        return f"""
          <ellipse cx="350" cy="699" rx="177" ry="24" fill="#6d6150" opacity=".12"/>
          <path d="M298 239 L402 239 L402 288 L428 315 L448 352 L448 659
                   Q350 690 252 659 L252 352 L272 315 L298 288 Z"
                fill="{shade}" stroke="#fff9ef" stroke-opacity=".8" stroke-width="4"/>
          <path d="M310 213 L390 213 L390 251 L310 251 Z" fill="{accent}"/>
          <path d="M320 180 L380 180 L388 214 L312 214 Z" fill="{color}" stroke="{accent}" stroke-width="3"/>
          <path d="M268 373 L432 373 L432 548 L268 548 Z" fill="{accent}" opacity=".88"/>
          <path d="M281 388 L419 388 L419 533 L281 533 Z" fill="{color}"/>
          <path d="M350 403 L350 522" stroke="#fff7e7" stroke-width="2" opacity=".75"/>
          <path d="M264 584 L436 584" stroke="#fff7e7" stroke-width="2" opacity=".4"/>
        """

    if kind == "watch":
        return f"""
          <path d="M310 174 L390 174 L400 340 L400 476 L390 658 L310 658 L300 476 L300 340 Z"
                fill="{color}" opacity=".85"/>
          <path d="M350 275 A117 117 0 1 1 349.9 275 Z" fill="{shade}" stroke="{accent}" stroke-width="10"/>
          <circle cx="350" cy="392" r="94" fill="none" stroke="#f5ecda" stroke-width="2" opacity=".85"/>
          <path d="M350 307 L350 320 M435 392 L422 392 M350 477 L350 464 M265 392 L278 392"
                stroke="{accent}" stroke-width="5" stroke-linecap="round"/>
          <path d="M350 392 L350 329 M350 392 L397 416" stroke="#f8f2e5" stroke-width="5" stroke-linecap="round"/>
          <circle cx="350" cy="392" r="8" fill="{accent}"/>
          <path d="M400 377 L421 377 L421 407 L400 407 Z" fill="{accent}"/>
        """

    if kind == "shawl":
        return f"""
          <path d="M176 232 L508 208 L548 654 L215 690 Z" fill="{shade}" stroke="#fff9ef" stroke-opacity=".7" stroke-width="3"/>
          <path d="M194 257 L516 234 M209 629 L531 597" stroke="{accent}" stroke-width="9"/>
          <path d="M220 273 L503 251 M231 612 L522 581" stroke="#f6eee0" stroke-width="2" opacity=".8"/>
          <path d="M220 685 L207 724 M251 682 L239 722 M282 679 L270 718 M313 676 L301 715 M344 673 L333 712 M375 670 L364 709 M406 667 L395 706 M437 664 L426 703 M468 661 L457 700 M499 658 L488 697"
                stroke="{accent}" stroke-width="4" stroke-linecap="round"/>
          <path d="M210 296 L495 275 M218 329 L499 308 M226 362 L502 341 M234 395 L505 374"
                stroke="{accent}" stroke-width="2" opacity=".48"/>
        """

    return garment_art("tunic", color, accent, index)


def make_svg(index, title, kind, color, accent):
    title_safe = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    art = garment_art(kind, color, accent, index)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="700" height="900" viewBox="0 0 700 900" role="img" aria-labelledby="title-{index} desc-{index}">
  <title id="title-{index}">{title_safe}</title>
  <desc id="desc-{index}">Original ALYN studio illustration of {title_safe}.</desc>
  <defs>
    <linearGradient id="backdrop-{index}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f8f5ef"/>
      <stop offset=".58" stop-color="#eee9e0"/>
      <stop offset="1" stop-color="#e6dfd3"/>
    </linearGradient>
    <linearGradient id="cloth-{index}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{color}"/>
      <stop offset=".48" stop-color="{color}"/>
      <stop offset=".52" stop-color="{color}"/>
      <stop offset="1" stop-color="{color}"/>
    </linearGradient>
    <linearGradient id="spot-{index}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".68"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <filter id="shadow-{index}" x="-40%" y="-30%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="17"/>
    </filter>
    <pattern id="grain-{index}" width="9" height="9" patternUnits="userSpaceOnUse">
      <path d="M0 3 H9 M0 7 H9" stroke="#fff" stroke-opacity=".08" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="700" height="900" fill="url(#backdrop-{index})"/>
  <path d="M67 0 H515 Q629 118 629 300 V900 H68 Z" fill="url(#spot-{index})" opacity=".52"/>
  <circle cx="542" cy="180" r="106" fill="{accent}" opacity=".13"/>
  <path d="M518 0 H700 V900 H590 Q652 605 590 342 Q548 157 518 0 Z" fill="{color}" opacity=".055"/>
  <circle cx="108" cy="660" r="128" fill="{accent}" opacity=".065"/>
  <path d="M64 751 H636" stroke="#d7cdbd" stroke-width="2"/>
  <path d="M70 754 H630" stroke="#fff" stroke-opacity=".7" stroke-width="1"/>
  <ellipse cx="350" cy="739" rx="218" ry="25" fill="#51483e" opacity=".15" filter="url(#shadow-{index})"/>
  <g>{art}</g>
  <rect x="0" y="0" width="700" height="900" fill="url(#grain-{index})" opacity=".45"/>
  <text x="44" y="57" fill="#6f5b41" font-family="Georgia,serif" font-size="15" letter-spacing="4">ALYN  /  STUDIO</text>
  <text x="656" y="57" text-anchor="end" fill="#897c69" font-family="Arial,sans-serif" font-size="12" letter-spacing="2">NO. {index:02d}</text>
  <text x="350" y="824" text-anchor="middle" fill="#332e28" font-family="Georgia,serif" font-size="{"14" if len(title) > 38 else "17"}" letter-spacing="1">{title_safe}</text>
  <text x="350" y="851" text-anchor="middle" fill="#8c6d46" font-family="Arial,sans-serif" font-size="10" letter-spacing="3">CRAFTED FOR EVERY DAY</text>
</svg>
"""


def make_lookbook_art(filename, product_index, title, color, accent):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700">
  <defs>
    <linearGradient id="lookbook-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f8f4ec"/>
      <stop offset="1" stop-color="#e6ded1"/>
    </linearGradient>
    <linearGradient id="lookbook-glow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity=".66"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="700" fill="url(#lookbook-bg)"/>
  <path d="M0 0 H795 Q1000 300 815 700 H0 Z" fill="url(#lookbook-glow)"/>
  <circle cx="1020" cy="210" r="220" fill="{accent}" opacity=".13"/>
  <circle cx="1060" cy="550" r="280" fill="{color}" opacity=".07"/>
  <path d="M46 64 V636" stroke="{accent}" stroke-width="2" opacity=".8"/>
  <text x="88" y="113" fill="#806746" font-family="Arial,sans-serif" font-size="16" letter-spacing="5">ALYN  /  THE COLLECTION</text>
  <text x="88" y="237" fill="#282721" font-family="Georgia,serif" font-size="59">{title}</text>
  <path d="M88 276 H430" stroke="{accent}" stroke-width="3"/>
  <text x="88" y="327" fill="#635c51" font-family="Arial,sans-serif" font-size="18" letter-spacing="2">CONSIDERED DESIGN. TIMELESS CRAFT.</text>
  <text x="88" y="611" fill="#806746" font-family="Arial,sans-serif" font-size="14" letter-spacing="3">LAHORE  ·  KARACHI  ·  EVERYWHERE</text>
  <image href="../products/alyn-{1001 + product_index:04d}.svg" x="676" y="12" width="500" height="648" preserveAspectRatio="xMidYMid meet"/>
</svg>
"""


def main():
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    os.makedirs(LOOKBOOK_PATH, exist_ok=True)
    for index in range(54):
        base = PRODUCTS[index % len(PRODUCTS)]
        edition = index // len(PRODUCTS) + 1
        title = base[0] if edition == 1 else f"{base[0]} — Edition 0{edition}"
        color, accent = palette_for(index)
        image_path = os.path.join(OUTPUT_PATH, f"alyn-{1001 + index:04d}.svg")
        with open(image_path, "w", encoding="utf-8") as image_file:
            image_file.write(make_svg(index + 1, title, base[5], color, accent))

    for filename, product_index, title in (
        ("ceremonial.svg", 8, "Heritage, redefined."),
        ("waistcoat.svg", 3, "The art of layering."),
        ("tailoring.svg", 9, "Made for the moment."),
        ("weekend.svg", 16, "Ease, with intention."),
    ):
        color, accent = palette_for(product_index)
        lookbook_path = os.path.join(LOOKBOOK_PATH, filename)
        with open(lookbook_path, "w", encoding="utf-8") as image_file:
            image_file.write(
                make_lookbook_art(filename, product_index, title, color, accent)
            )
    print(f"Generated 54 distinct product illustrations in {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
