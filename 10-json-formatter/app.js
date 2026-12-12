(() => {
  const source=document.querySelector('#source'),output=document.querySelector('#output'),status=document.querySelector('#status');
  function parse(){try{return {value:JSON.parse(source.value),error:null};}catch(e){return {value:null,error:e.message};}}
  function show(mode){const parsed=parse();if(parsed.error){status.textContent='Invalid JSON: '+parsed.error;output.value='';return;}output.value=mode==='minify'?JSON.stringify(parsed.value):JSON.stringify(parsed.value,null,2);status.textContent=mode==='validate'?'Valid JSON.':mode==='minify'?'JSON minified.':'JSON formatted.';}
  document.querySelector('#format').addEventListener('click',()=>show('format'));
  document.querySelector('#minify').addEventListener('click',()=>show('minify'));
  document.querySelector('#validate').addEventListener('click',()=>show('validate'));
  document.querySelector('#clear').addEventListener('click',()=>{source.value='';output.value='';status.textContent='Cleared.';source.focus();});
  document.querySelector('#copy').addEventListener('click',async()=>{if(!output.value){status.textContent='There is no output to copy.';return;}try{await navigator.clipboard.writeText(output.value);status.textContent='Output copied.';}catch(_){output.focus();output.select();status.textContent='Clipboard unavailable. Output selected for manual copy.';}});
})();
