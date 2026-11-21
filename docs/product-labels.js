(() => {
  const materialTerms = {
    'japanese acetate':['Acetato japonés','Japanese acetate','Acétate japonais'],
    'acetate':['Acetato','Acetate','Acétate'],
    'japanese titanium':['Titanio japonés','Japanese titanium','Titane japonais'],
    'titanium':['Titanio','Titanium','Titane'],
    'japanese acetate / titanium':['Acetato japonés y titanio','Japanese acetate and titanium','Acétate japonais et titane'],
    'titanium/acetate':['Titanio y acetato','Titanium and acetate','Titane et acétate'],
    'acetate/titanium':['Acetato y titanio','Acetate and titanium','Acétate et titane'],
    'japanese titanium with acetate detail':['Titanio japonés con detalles de acetato','Japanese titanium with acetate details','Titane japonais avec détails en acétate'],
    'japanese titanium with threaded tube screw system':['Titanio japonés con sistema de tornillo tubular roscado','Japanese titanium with a threaded tube screw system','Titane japonais avec système de vis tubulaire filetée'],
    'japanese acetate with titanium details':['Acetato japonés con detalles de titanio','Japanese acetate with titanium details','Acétate japonais avec détails en titane'],
    'japanese titanium with japanese acetate rims':['Titanio japonés con aros de acetato japonés','Japanese titanium with Japanese acetate rims','Titane japonais avec cercles en acétate japonais'],
    'japanese acetate with custom titanium end-piece':['Acetato japonés con terminal de titanio diseñado para el modelo','Japanese acetate with a custom titanium endpiece','Acétate japonais avec tenon en titane spécifique au modèle'],
    'custom sculpted titanium temple with threaded tube screw system':['Titanio esculpido con sistema de tornillo tubular roscado','Sculpted titanium with a threaded tube screw system','Titane sculpté avec système de vis tubulaire filetée'],
    'japanese titanium with plastic side shields':['Titanio japonés con protecciones laterales de plástico','Japanese titanium with plastic side shields','Titane japonais avec coques latérales en plastique'],
    'japanese titanium with titanium interlocking side shields':['Titanio japonés con protecciones laterales de titanio entrelazadas','Japanese titanium with interlocking titanium side shields','Titane japonais avec coques latérales en titane imbriquées'],
    'japanese titanium with custom end-piece and threaded tube screw system':['Titanio japonés con terminal específico y sistema de tornillo tubular roscado','Japanese titanium with a custom endpiece and threaded tube screw system','Titane japonais avec tenon spécifique et système de vis tubulaire filetée'],
    'titanium with enamel details':['Titanio con detalles de esmalte','Titanium with enamel details','Titane avec détails émaillés'],
    'titanium with fluted round component':['Titanio con componente circular acanalado','Titanium with a fluted round component','Titane avec élément rond cannelé'],
    'titanium with knurled round component':['Titanio con componente circular moleteado','Titanium with a knurled round component','Titane avec élément rond moleté'],
    'rimless with japanese titanium structure':['Montura al aire con estructura de titanio japonés','Rimless construction with a Japanese titanium structure','Monture percée avec structure en titane japonais'],
    'rimless with japanese titanium bridge':['Montura al aire con puente de titanio japonés','Rimless construction with a Japanese titanium bridge','Monture percée avec pont en titane japonais'],
    'custom titanium temple':['Titanio diseñado para el modelo','Custom titanium','Titane spécifique au modèle'],
    'japanese titanium structure with acetate rims':['Estructura de titanio japonés con aros de acetato','Japanese titanium structure with acetate rims','Structure en titane japonais avec cercles en acétate'],
    'japanese acetate with titanium side shields':['Acetato japonés con protecciones laterales de titanio','Japanese acetate with titanium side shields','Acétate japonais avec coques latérales en titane'],
    'japanese titanium with enamel details':['Titanio japonés con detalles de esmalte','Japanese titanium with enamel details','Titane japonais avec détails émaillés'],
    'ski mask with aluminium details':['Máscara de esquí con detalles de aluminio; material base no especificado','Ski mask with aluminium details; main frame material not specified','Masque de ski avec détails en aluminium ; matière de la structure non précisée'],
    'not applicable — strap fastening':['No aplica: sujeción mediante cinta','Not applicable: strap fastening','Sans objet : maintien par sangle']
  };
  const index = lang => ({es:0,en:1,fr:2})[lang];
  function material(value,lang){return materialTerms[String(value||'').toLowerCase().replace(/\s+/g,' ').trim()]?.[index(lang)] || '';}
  window.AKONI_LABELS = {material,materialTerms};
})();
