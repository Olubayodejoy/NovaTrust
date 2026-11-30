const form = document.querySelector('#scenario');
const error = document.querySelector('#error');
const status = document.querySelector('#status');
const score = document.querySelector('#score');
const fill = document.querySelector('#fill');
const title = document.querySelector('#prediction-title');
const scoreWrap = document.querySelector('#score-wrap');
const nextSteps = document.querySelector('#next-steps');
const guidance = document.querySelector('#guidance-list');
function resetPrediction(message) {
  title.textContent = 'Ready when you are.';
  title.classList.remove('positive', 'negative');
  scoreWrap.hidden = true; nextSteps.hidden = true; fill.style.width = '0';
  status.textContent = message; error.textContent = '';
}
document.querySelector('#sample').addEventListener('click', () => {
  Object.entries({ApplicantIncome:5000, CoapplicantIncome:1500, LoanAmount:130, Loan_Amount_Term:360, Credit_History:1}).forEach(([key,val]) => form.elements[key].value=val);
  form.elements.fictional.checked=false;
  resetPrediction('Sample loaded. Confirm the details and check eligibility.');
});
form.addEventListener('input', () => resetPrediction('Check eligibility to update your result.'));
form.addEventListener('submit', async e => {
  e.preventDefault();
  const payload=Object.fromEntries([...new FormData(form)].map(([k,v])=>[k,k==='fictional'?true:Number(v)]));
  const button=form.querySelector('[type=submit]'), sampleButton=document.querySelector('#sample'), fields=[...form.querySelectorAll('input, select')];
  button.disabled=true; sampleButton.disabled=true; fields.forEach(field=>field.disabled=true);
  resetPrediction('Checking eligibility…');
  try {
    const response=await fetch('/api/scenario',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload),cache:'no-store'});
    if(!response.ok) throw Error('Please check the details and try again.');
    const data=await response.json();
    if(![0,1].includes(data.predicted_class)||typeof data.score!=='number') throw Error('The application needs an update. Restart the server and refresh the page.');
    const positive=data.predicted_class===1;
    title.textContent=positive?'Predicted Eligible':'Predicted Not Eligible';
    title.classList.add(positive?'positive':'negative');
    status.textContent=positive?'The model predicts a positive outcome for this scenario.':'The model predicts a negative outcome for this scenario.';
    const pct=(data.score*100).toFixed(1);
    score.innerHTML=pct+'<small>%</small>'; fill.style.width=pct+'%'; scoreWrap.hidden=false;
    const items=positive?['Review repayment terms and affordability.','Compare available loan products and their costs.','Confirm actual eligibility with a licensed lender.']:['Review the scenario details for accuracy.','Consider your repayment budget and existing financial commitments.','Discuss eligibility requirements and other options with a licensed lender.'];
    guidance.replaceChildren();
    items.forEach(item=>{const li=document.createElement('li');li.textContent=item;guidance.append(li);});
    nextSteps.hidden=false;
  } catch(e){error.textContent=e.message; status.textContent='No result available.';}
  finally{button.disabled=false; sampleButton.disabled=false; fields.forEach(field=>field.disabled=false);}
});
