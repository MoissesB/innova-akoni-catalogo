"""Build the three complete interface dictionaries from reviewed copy."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
baseline = json.loads((ROOT/'data/ui-copy-baseline.json').read_text(encoding='utf-8'))
reviewed = json.loads((ROOT/'data/ui-copy-reviewed.json').read_text(encoding='utf-8'))
es = baseline['es']
es.update({'finishSingular':'acabado','modelSingular':'modelo','view':'Ver','materialFamily':'Tipo de material','notSpecified':'No especificado por la marca','japan':'Japón','language':'Idioma','menuOpen':'Abrir menú','menuClose':'Cerrar menú','navigation':'Navegación principal','close':'Cerrar','dockShow':'Mostrar barra de marcas','dockHide':'Ocultar barra de marcas','catalogStrip':'CATÁLOGO AKONI · INNOVA BOUTIQUE','imageCredit':'© AKONI EYEWEAR · IMÁGENES DE AKONI','loadError':'No se pudo cargar el catálogo. Actualiza la página e inténtalo de nuevo.','materialPlastic':'Acetato / plástico','materialMetal':'Metal','materialMixed':'Materiales combinados','collectionLines':'AKONI · LÍNEAS','craftEyebrow':'PRECISIÓN SUIZA · ARTESANÍA JAPONESA','astrolisAlt':'Detalle de la montura Akoni Astrolis'})
es.update({'materialAcetate':'Acetato / plástico','materialTitanium':'Titanio / metal','materialAcetateBody':'El acetato aporta profundidad, color y carácter a las monturas. Cada ficha indica cuándo se utiliza acetato japonés.','materialTitaniumBody':'El titanio combina ligereza y resistencia. Las fichas detallan los materiales del frontal y de las varillas.','materialCombinedBody':'El acetato y el titanio se combinan en estructuras superpuestas, donde cada pieza cumple una función en el diseño.'})
es['chapters'] = [
 {'n':'01','title':'Diseño con intención','text':'Nacida en Suiza en 2020, Akoni explora la proporción, la arquitectura y el detalle. Cada línea busca una expresión reconocible que conserve su carácter con el tiempo.','image':'media/brand-precision.jpg','alt':'Diseño y proporciones de una montura Akoni'},
 {'n':'02','title':'El oficio japonés','text':'La fabricación en Japón reúne titanio, acetato y acabados de precisión. Cada componente contribuye al equilibrio entre forma, ajuste y comodidad.','image':'media/detail-craft.jpg','alt':'Detalle de la artesanía de Akoni'},
 {'n':'03','title':'Mirar más allá','text':'Las colecciones toman referencias de la astronomía, la arquitectura y el diseño de objetos. Descubre las monturas y sus acabados en el catálogo seleccionado por Innova Boutique.','image':'media/editorial-stars.jpg','alt':'Campaña visual de Akoni'}]
copy = {'es':es, **reviewed}
for lang, values in copy.items():
    missing=set(es)-set(values)
    if missing: raise ValueError(f'{lang}: missing {missing}')
(ROOT/'docs/locales.js').write_text('window.AKONI_COPY = '+json.dumps(copy,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print('Built complete ES / EN / FR interface dictionaries')
