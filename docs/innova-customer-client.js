(function(){
  'use strict';
  if(window.INNOVA_CUSTOMER_CATALOG)return;
  const embedded=window.parent!==window;let origin=location.origin,supported=false;
  if(embedded){try{origin=new URL(document.referrer).origin;}catch{origin='https://innova-boutique.com';}}
  const allowed=origin==='https://innova-boutique.com'||/^http:\/\/(?:127\.0\.0\.1|localhost):\d+$/.test(origin);
  const required=new URLSearchParams(location.search).get('customerAccess')==='1';
  const pending=new Map(),sameItem=new Map();
  window.addEventListener('message',event=>{
    if(!embedded||!allowed||event.source!==window.parent||event.origin!==origin)return;
    if(event.data?.type==='innova-customer:capabilities'){supported=Boolean(event.data.ready);return;}
    if(event.data?.type!=='innova-customer:add-result')return;
    const task=pending.get(event.data.id);if(!task)return;pending.delete(event.data.id);
    if(event.data.error)task.reject(new Error(event.data.error));else task.resolve(event.data);
  });
  const ping=()=>{if(embedded&&allowed)window.parent.postMessage({type:'innova-customer:capabilities'},origin);};
  ping();const polling=setInterval(ping,1000);setTimeout(()=>clearInterval(polling),20000);
  async function ready(){
    for(let i=0;i<200;i++){
      if(embedded?supported:window.INNOVA_CUSTOMER_READY)return;
      ping();await new Promise(r=>setTimeout(r,100));
    }throw new Error('customer_access_unavailable');
  }
  function add(item){
    const key=[item.brand,item.key,item.quantity].join('|');if(sameItem.has(key))return sameItem.get(key);
    const id=crypto.randomUUID();const promise=(async()=>{
      await ready();
      if(!embedded)return window.INNOVA_CUSTOMER_REQUEST_ADD({id,item});
      return new Promise((resolve,reject)=>{pending.set(id,{resolve,reject});window.parent.postMessage({type:'innova-customer:add',id,item},origin);});
    })().finally(()=>sameItem.delete(key));sameItem.set(key,promise);return promise;
  }
  window.INNOVA_CUSTOMER_CATALOG={get enabled(){return embedded?(allowed&&(required||supported)):Boolean(window.INNOVA_CUSTOMER_REQUIRED);},add};
})();
