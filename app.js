
async function init(){const r=await fetch('summary.json');const d=await r.json();const f=d.full_dataset,c=d.complete_dispute_cohort;
document.getElementById('period').textContent=d.source.date_received_min+' to '+d.source.date_received_max;
const items=[[f.rows.toLocaleString(),'Complaints in full file'],[(f.timely_yes/f.rows*100).toFixed(2)+'%','Marked timely response'],[f.dispute_known.toLocaleString(),'Known dispute statuses'],[(f.dispute_yes/f.dispute_known*100).toFixed(2)+'%','Disputed among known statuses']];
document.getElementById('kpis').innerHTML=items.map(x=>`<div class="kpi"><b>${x[0]}</b><span>${x[1]}</span></div>`).join('');
const rates=c.timely_dispute_rates;
if(!rates || !rates.Yes || !rates.No){
  throw new Error('summary.json is missing complete_dispute_cohort.timely_dispute_rates (Yes/No counts and rates).');
}
const rows=[
  ['Timely response',Number(rates.Yes.rate_pct),Number(rates.Yes.disputed_yes),Number(rates.Yes.denominator)],
  ['Not timely',Number(rates.No.rate_pct),Number(rates.No.disputed_yes),Number(rates.No.denominator)]
];
if(rows.some(x=>x.slice(1).some(v=>!Number.isFinite(v)))){
  throw new Error('summary.json contains invalid timely dispute rate values.');
}
document.getElementById('timelyChart').innerHTML=rows.map(x=>`<div class="barrow"><div class="barlabel">${x[0]}</div><div class="bartrack"><div class="barfill" style="width:${x[1]}%"></div></div><div class="barvalue">${x[1].toFixed(2)}%</div></div>`).join('');
document.getElementById('timelySource').textContent=`Source: summary computed from Consumer_Complaints.csv. Filter: Date received before 1 April 2017; denominator is known Consumer disputed? status. Timely: ${rows[0][2].toLocaleString()} / ${rows[0][3].toLocaleString()}; not timely: ${rows[1][2].toLocaleString()} / ${rows[1][3].toLocaleString()}.`;
const cats=d.response_categories_complete_cohort.filter(x=>x.dispute_rate_pct!==null);
document.getElementById('responseTable').innerHTML=`<table><thead><tr><th>Company response category</th><th>Complaints</th><th>Disputed</th><th>Dispute rate</th></tr></thead><tbody>${cats.map(x=>`<tr><td>${x.response_category}</td><td>${x.complaints.toLocaleString()}</td><td>${x.disputed_n.toLocaleString()}</td><td>${x.dispute_rate_pct.toFixed(2)}%</td></tr>`).join('')}</tbody></table>`;
document.getElementById('sourceDetails').textContent=`${d.source.dataset_name}; ${d.source.rows.toLocaleString()} records and ${d.source.columns} columns; received ${d.source.date_received_min} to ${d.source.date_received_max}. Complete dispute cohort: ${c.rows.toLocaleString()} records through March 2017.`;
const form=document.getElementById('concernForm');
const trace=document.getElementById('concernTrace');
function escapeHtml(value){
  return String(value).replace(/[&<>"']/g, ch => ({
    '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'
  }[ch]));
}
function render(){
  const a=JSON.parse(localStorage.getItem('nexa-demo-concerns')||'[]');
  trace.innerHTML=a.length
    ? '<h3>Local demonstration trace</h3>'+a.map(x =>
        `<div class="traceitem"><b>${escapeHtml(x.id)}</b> · ${escapeHtml(x.time)}<br>${escapeHtml(x.type)}<br>${escapeHtml(x.text)}</div>`
      ).join('')
    : '<p class="source-note">No demonstration concerns saved in this browser.</p>';
}
form.addEventListener('submit',e=>{e.preventDefault();const type=document.getElementById('concernType').value,text=document.getElementById('concernText').value.trim();if(!type||!text)return;const a=JSON.parse(localStorage.getItem('nexa-demo-concerns')||'[]');const entry={id:'DEMO-'+Date.now().toString().slice(-8),time:new Date().toLocaleString(),type,text};a.unshift(entry);localStorage.setItem('nexa-demo-concerns',JSON.stringify(a));form.reset();document.getElementById('formStatus').textContent='Saved on this device only. This is not a real submission to a bank.';render()});render();document.getElementById('clearTrace').addEventListener('click',()=>{localStorage.removeItem('nexa-demo-concerns');document.getElementById('formStatus').textContent='Local demonstration trace cleared from this browser.';render()});
}init().catch(e=>{
  console.error('NexaBank dashboard failed to initialise:',e);
  const msg=document.createElement('p');
  msg.style.padding='20px';
  msg.textContent='The dashboard could not load its data. Check that summary.json is present, valid, and contains the required timely_dispute_rates data. Details are in the browser console.';
  document.body.appendChild(msg);
});
