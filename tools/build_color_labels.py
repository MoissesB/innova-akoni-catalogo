"""Create finish labels with eyewear-specific French wording, keeping source codes intact."""
import json
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE={
'black':'noir','blue':'bleu','navy':'bleu marine','navy blue':'bleu marine','blue navy':'bleu marine','brown':'brun','grey':'gris','green':'vert','white':'blanc','olive':'olive','light olive':'olive clair','dark olive':'olive foncé','gold':'or','silver':'argent','rose gold':'or rose','white gold':'or blanc','yellow gold':'or jaune','platinum gold':'or platine','palladium':'palladium','black palladium':'palladium noir','black rhodium':'rhodium noir','black iron':'noir fer','iron black':'noir fer','pewter':'étain','bronze':'bronze','amber':'ambre','burgundy':'bordeaux','cherry':'cerise','pink':'rose','nova pink':'rose Nova','taupe':'taupe','warm taupe':'taupe chaud','sand':'sable','nude grey':'gris nude','nude blue grey':'gris bleu nude','blue grey':'gris bleu','light blue':'bleu clair','dark blue':'bleu foncé','dark brown':'brun foncé','light brown':'brun clair','dark grey':'gris foncé','light grey':'gris clair','medium grey':'gris moyen','light rose':'rose clair','deep emerald green':'vert émeraude profond','deep emerald':'émeraude profond','bright emerald green':'vert émeraude vif','emerald':'émeraude','emerald green':'vert émeraude','light deep emerald green':'vert émeraude clair','light deep emerald':'émeraude clair','dusty blue':'bleu grisé','smoke green':'vert fumé','orange':'orange','cloudy orange':'orange opalescent','cloudy white':'blanc opalescent','havana':'écaille havane','dark havana':'écaille havane foncée','light havana':'écaille havane claire','red havana':'écaille havane rouge','tortoise':'écaille','dark tortoise':'écaille foncée','green tortoise':'écaille verte','green tortoise swirl':'écaille verte marbrée','brown pink':'brun rosé','clear':'transparent','crystal clear':'transparent','azure':'azur','senape':'Senape','brandy':'Brandy','moonlight':'Moonlight','mars':'Mars','g-15':'G-15','g15':'G15','mint':'menthe','yellow':'jaune','machine silver':'argent usiné'}
BASE.update({'dark gray':'gris foncé','light yellow gold':'or jaune clair','pearl blue':'bleu perlé','scraped':'texturé'})
unmatched=set()
def clean(value):
    s=re.sub(r'\s+',' ',value).strip()
    for a,b in [('Burshed','Brushed'),('Bushed','Brushed'),('Bushed','Brushed'),('Cryatal','Crystal'),('Ligth','Light'),('White. Gold','White Gold'),('12kGold','12k Gold')]: s=s.replace(a,b)
    s=re.sub(r'\b12K\b','12k',s,flags=re.I)
    s=re.sub(r'\bw\s*/\s*',' with ',s,flags=re.I)
    s=re.sub(r'\bw (?=[A-Z])','with ',s)
    s=s.replace('–',' - ').replace('Black-Antiqued','Black - Antiqued').replace('Black-Yellow','Black - Yellow')
    s=re.sub(r'(?<=\w)- (?=\w)',' - ',s)
    s=re.sub(r'\s+',' ',s).strip()
    return s
def colour(s):
    s=s.strip().lower()
    if s in BASE:return BASE[s]
    if s=='2 micron 18k gold':return 'or 18 carats, placage de 2 microns'
    if s=='12k gold':return 'or 12 carats'
    if ' and ' in s:return ' et '.join(colour(x) for x in s.split(' and '))
    if ' / ' in s:return ' / '.join(colour(x) for x in s.split(' / '))
    if ' to ' in s:return 'dégradé '+ ' / '.join(colour(x) for x in s.split(' to '))
    if s.startswith('new '): return colour(s[4:])
    if s=='12k brushed gold':return 'or 12 carats brossé'
    if s.startswith('with clip-on '):return 'clip solaire '+colour(s[13:])
    if s.endswith(' flash mirror'):return colour(s[:-13])+' à effet miroir'
    if s.endswith(' lens'):return colour(s[:-5])
    if s.startswith('solid '):return colour(s[6:])+' opaque'
    if s.startswith('matte '):return colour(s[6:])+' mat'
    if s.startswith('brushed shiny '):return colour(s[14:])+' brossé brillant'
    if s.startswith('brushed '):return colour(s[8:])+' brossé'
    if s.startswith('shiny '):return colour(s[6:])+' brillant'
    if s.startswith('antique '):return colour(s[8:])+' vieilli'
    if s.startswith('antiqued '):return colour(s[9:])+' vieilli'
    if s.startswith('scraped '):return colour(s[8:])+' texturé'
    if s.endswith(' (scraped)'):return colour(s[:-10])+' texturé'
    if s.startswith('crystal '):return colour(s[8:])+' translucide'
    if s.endswith(' crystal'):return colour(s[:-8])+' translucide'
    if s.startswith('dark crystal '):return colour('dark '+s[13:])+' translucide'
    if s.startswith('light crystal '):return colour('light '+s[14:])+' translucide'
    if s.endswith(' swirl'):return colour(s[:-6])+' marbré'
    if s.endswith(' enamel'):return 'émail '+colour(s[:-7])
    if s.endswith(' acetate'):return 'acétate '+colour(s[:-8])
    if s.endswith(' details'):return 'détails '+colour(s[:-8])
    if s.endswith(' side shields'):return 'coques latérales '+colour(s[:-13])
    if s.endswith(' side shield'):return 'coques latérales '+colour(s[:-12])
    if s.endswith(' gradient'):return 'dégradé '+colour(s[:-9])
    if s.endswith(' polarized'):return colour(s[:-10])+' polarisant'
    if s.startswith('photochromic '):return colour(s[13:])+' photochromique'
    if s.endswith(' brushed'):return colour(s[:-8])+' brossé'
    if ' (or ' in s and s.endswith(')'):
        a,b=s[:-1].split(' (or ');return colour(a)+' (ou '+colour(b)+')'
    unmatched.add(s)
    return s
def lens(s):
    s=s.lower().strip()
    ar=bool(re.search(r'\b(?:ar|a/r)\b',s));s=re.sub(r'\s*\+?\s*\bar\b','',s).strip()
    s=re.sub(r'\bnew akoni\b','',s).strip()
    s=re.sub(r'\blenses?\b','',s).strip()
    high_contrast='h/c ' in s
    s=s.replace('h/c ','')
    photochromic='photochromic ' in s
    s=s.replace('photochromic ','')
    mirror=''
    m=re.search(r'(black|silver|gold) (?:flash )?mirror',s)
    if m:
        mirror=' à effet miroir '+{'black':'noir','silver':'argenté','gold':'doré'}[m[1]]
        s=(s[:m.start()]+s[m.end():]).strip(' -/ ')
    if ' to ' in s:base='verres à '+colour(s.replace(' gradient',''))
    elif 'gradient' in s:base='verres à dégradé '+colour(s.replace('gradient','').strip())
    elif s:base=('verres photochromiques ' if photochromic else 'verres ')+colour(s)
    else:base=''
    return base+mirror+(' à haut contraste' if high_contrast else '')+(' avec traitement antireflet' if ar else '')
def french(source):
    s=clean(source)
    limited=bool(re.search(r'\(LIMITED EDITION\)|\bLTD\b',s));s=re.sub(r'\(LIMITED EDITION\)|\bLTD\s*-?\s*','',s).strip()
    parts=re.split(r'\s+-\s+|\s+–\s+',s)
    output=[];in_lens=False
    for part in parts:
        if not part:continue
        # "with" separates frame details from lens descriptions in the workbook.
        sub=re.split(r'\s+with\s+',part,flags=re.I)
        first=sub.pop(0)
        if re.search(r'\blens(?:es)?\b|\bgradient\b|\bpolarized\b|mirror|^AR$|^G-?15$',first,re.I):in_lens=True
        if first.lower().startswith('with clip-on '):
            output.append('clip solaire '+colour(first[13:]));in_lens=False;continue
        if first.lower()=='ar':
            output.append('traitement antireflet');continue
        if first.lower().endswith('flash'):
            output.append('effet miroir '+colour(first[:-5]));continue
        if re.search(r'\blenses?\b',first,re.I) or in_lens:output.append(lens(first))
        elif first:output.append(colour(first))
        for part in sub:
            if part.lower().startswith('clip-on '):output.append('clip solaire '+colour(part[8:]));continue
            if re.search(r'lenses?|gradient|^dark |^light |^g-?15|^senape|^medium |^brown to|^dark brown|^photochromic|mirror',part,re.I):
                output.append(lens(part));in_lens=True
            else:output[-1]+=' avec '+colour(part)
    result=' · '.join(x.strip() for x in output if x.strip())
    result=result.replace('verres transparent','verres transparents').replace('verres bleu ·','verres bleus ·').replace('verres noir ·','verres noirs ·').replace(' polarisant',' polarisants').replace(' · à effet miroir',' · effet miroir')
    result=result.replace('verres bleu à','verres bleus à').replace('verres vert à','verres verts à')
    result=result.replace('avec détails argent','avec détails argentés').replace('avec détails or','avec détails en finition or')
    return result+(' · édition limitée' if limited else '')
def main():
    products=json.loads((ROOT/'docs/data/catalog.json').read_text(encoding='utf-8'))
    labels={}
    for source in sorted({v['color'] for p in products for v in p['variants']}):
        if not source:continue
        en=clean(source).replace(' - AR',' · anti-reflective coating').replace(' - Scraped',' - textured').replace('Scraped ','Textured ')
        labels[source]={'en':en,'fr':french(source)}
    (ROOT/'docs/data/colour-labels.json').write_text(json.dumps(labels,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Unmatched phrases:',sorted(unmatched))
    print('Finish labels:',len(labels))
if __name__=='__main__':main()
