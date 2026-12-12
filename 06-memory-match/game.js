(() => {
  const symbols=['◆','●','▲','★','♥','☀','♫','✿'], board=document.querySelector('#board');
  const movesEl=document.querySelector('#moves'),pairsEl=document.querySelector('#pairs'),status=document.querySelector('#status');
  let cards=[], first=null, lock=false, moves=0, pairs=0;
  function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
  function start(){cards=shuffle(symbols.flatMap((symbol,i)=>[{id:i*2,symbol,matched:false},{id:i*2+1,symbol,matched:false}]));first=null;lock=false;moves=0;pairs=0;movesEl.textContent='0';pairsEl.textContent='0 / 8';status.textContent='Choose a card to begin.';render();}
  function render(){board.replaceChildren();cards.forEach(card=>{const b=document.createElement('button');b.className='card'+(card.matched?' matched':'');b.type='button';b.setAttribute('aria-label',card.matched?`Matched ${card.symbol}`:'Hidden card');b.setAttribute('aria-pressed',String(card.matched||first===card.id));b.textContent=card.matched||first===card.id?card.symbol:'?';b.disabled=card.matched;b.addEventListener('click',()=>choose(card.id));board.append(b);});}
  function choose(id){if(lock)return;const card=cards.find(c=>c.id===id);if(!card||card.matched||first===id)return;if(first===null){first=id;render();return;}moves++;movesEl.textContent=moves;const prior=cards.find(c=>c.id===first);if(prior.symbol===card.symbol){prior.matched=card.matched=true;pairs++;pairsEl.textContent=`${pairs} / 8`;first=null;status.textContent=pairs===8?`Completed in ${moves} moves!`:'Pair found.';render();}else{const old=first;first=null;lock=true;status.textContent='No match. Try again.';render();setTimeout(()=>{lock=false;render();},700);}}
  document.querySelector('#restart').addEventListener('click',start);start();
})();
