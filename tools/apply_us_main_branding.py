"""Apply the approved fixed footer locally; never uploads or redraws products."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]

def apply(source, destination, seller, marketplace, photo_index):
    if (seller, marketplace, photo_index) != ('gandakorea', 'EBAY_US', 0):
        raise ValueError('Branding is only for gandakorea / EBAY_US / photo 0')
    source, destination = Path(source), Path(destination)
    if destination.exists() or source.resolve() == destination.resolve():
        raise ValueError('Use a new destination; existing images must be preserved')
    spec = json.loads((ROOT / 'assets/branding/gandakorea/us-main-taegeuk-v3.json').read_text())
    asset = ROOT / spec['asset']
    if hashlib.sha256(asset.read_bytes()).hexdigest() != spec['sha256']:
        raise ValueError('Approved asset hash mismatch')
    original = Image.open(source).convert('RGB')
    footer = Image.open(asset).convert('RGB')
    if original.size != (1000, 1000) or footer.size != (1000, 250):
        raise ValueError('Expected 1000x1000 source and 1000x250 fixed footer')
    # Only a blank lower area or the documented existing OEM badge is allowed.
    # Reject collisions instead of erasing, scaling or redrawing products.
    for y in range(750, 1000):
        for x in range(1000):
            if 25 <= x < 175 and 750 <= y < 905:
                continue
            if min(original.getpixel((x, y))) < 235:
                raise ValueError(f'Nonblank footer area at {x},{y}; inspect/re-layout from original')
    result = original.copy()
    result.paste(footer, (0, 750))
    assert ImageChops.difference(original.crop((0,0,1000,750)), result.crop((0,0,1000,750))).getbbox() is None
    destination.parent.mkdir(parents=True, exist_ok=True)
    result.save(destination, 'PNG')
    return {'source': str(source.resolve()), 'output': str(destination.resolve()),
            'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'output_sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
            'product_region_pixels_identical': True, 'footer_pixels_identical': True,
            'seller': seller, 'marketplace': marketplace, 'photoIndex': photo_index}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--seller', required=True)
    p.add_argument('--marketplace', required=True)
    p.add_argument('--photo-index', required=True, type=int)
    a = p.parse_args()
    print(json.dumps(apply(a.source,a.output,a.seller,a.marketplace,a.photo_index), ensure_ascii=False, indent=2))
