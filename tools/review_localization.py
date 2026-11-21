"""Apply the reviewed editorial copy and source-backed material corrections."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    path = ROOT / 'docs/data/catalog.json'
    products = json.loads(path.read_text(encoding='utf-8'))
    editorial = json.loads((ROOT / 'data/model-copy-en-fr.json').read_text(encoding='utf-8'))
    materials = json.loads((ROOT / 'data/material-corrections.json').read_text(encoding='utf-8'))
    report = {'reviewDate': '2026-11-21', 'models': len(products), 'variants': 0, 'missingMaterials': [], 'corrections': []}
    for product in products:
        key = product['name'].replace(' - ', '-').replace(' ', '').lower()
        entry = editorial.get(key)
        if not entry:
            raise ValueError('Missing reviewed copy: ' + key)
        product['descriptionEn'] = entry['en']
        product['descriptionFr'] = entry['fr']
        correction = materials.get(product['id'])
        for variant in product['variants']:
            report['variants'] += 1
            if correction:
                for field in ('frontMaterial', 'templeMaterial'):
                    variant[field] = correction[field]
                variant['materialSource'] = correction['source']
                variant['materialVerification'] = 'Official model construction; colour and fit variants retain the same material specification.'
                if correction.get('madeIn'):
                    variant['madeIn'] = correction['madeIn']
            elif not variant['frontMaterial'] or not variant['templeMaterial']:
                sibling = next((v for v in product['variants'] if v['frontMaterial'] and v['templeMaterial']), None)
                if sibling:
                    for field in ('frontMaterial', 'templeMaterial'):
                        if not variant[field]:
                            variant[field] = sibling[field]
                    variant['materialSource'] = 'Supplied Akoni product workbook: same model construction'
            if not variant['frontMaterial'] or not variant['templeMaterial']:
                report['missingMaterials'].append({'model': product['name'], 'sku': variant['sku'], 'url': variant['officialUrl']})
            text = ' '.join([variant['frontMaterial'], variant['templeMaterial']]).upper()
            groups = []
            if 'ACETATE' in text or 'PLASTIC' in text:
                groups.append('plastic')
            if 'TITANIUM' in text:
                groups.extend(['titanium', 'metal'])
            if any(term in text for term in ('METAL','ALUMINIUM','ALUMINUM')) and 'metal' not in groups:
                groups.append('metal')
            if 'plastic' in groups and 'metal' in groups:
                groups.append('combined')
            variant['materialGroups'] = groups
        if correction:
            report['corrections'].append({'model':product['id'], **correction})
    path.write_text(json.dumps(products, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    (ROOT / 'data/localization-material-review-20261121.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'corrections'}, ensure_ascii=False))

if __name__ == '__main__':
    main()
