// Actual browser smoke of the exact unpacked artifact; offline file:// and localhost.
// This does not establish a human review or legal applicability.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
const [assetDir, fullSha, httpEntry]=process.argv.slice(2);
if(!assetDir||!/^[a-f0-9]{40}$/.test(fullSha||'')||!httpEntry)throw Error('Usage: DIR SHA HTTP_ENTRY');
const entry=pathToFileURL(path.join(path.resolve(assetDir),'index.html')).href;
const pinnedReview=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../docs/reviews/accuracy-gate-2026-12-30.json'),'utf8'));
const key=id=>'UGR-'+id.slice(4).padStart(3,'0');
const opened=async(page,id)=>{await page.goto(entry+'#'+key(id));await page.locator('.badges b').waitFor()};
const getExport=async(page,lang='en')=>{const promise=page.waitForEvent('download');await page.getByRole('button',{name:lang==='th'?'ส่งออก JSON':'Export JSON'}).click();return JSON.parse(fs.readFileSync(await (await promise).path(),'utf8'))};
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox']});
 try {
  const context=await browser.newContext({offline:true,viewport:{width:1440,height:900},acceptDownloads:true});
  const page=await context.newPage(),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.goto(entry);await page.locator('.guide-questions').waitFor();
  assert.equal(await page.evaluate(()=>reviewReady),true);
  assert.match(await page.locator('.guide-questions').innerText(),/Universal AI Governance Knowledge Infrastructure/);
  await page.getByRole('button',{name:'ภาษาไทย'}).click();
  const heading=()=>page.locator('main h1').innerText();
  const waitLang=()=>page.waitForFunction(()=>document.documentElement.lang==='th');
  for(const route of [/^เรียนรู้/,/^พัฒนา/,/^ฝึกตรวจสอบ/,/^สำรวจ/]){
   await page.locator('.guide-routes').getByRole('link',{name:route}).click();
   await waitLang();assert.ok((await heading()).length>8);
   await page.goBack();await page.locator('.guide-questions').waitFor();await waitLang();
   await page.goForward();await waitLang();await page.goBack();await page.locator('.guide-questions').waitFor();await waitLang();
  }
  await page.locator('.guide-routes').getByRole('link',{name:/^ฝึกตรวจสอบ/}).click();
  await page.getByRole('link',{name:/เริ่มแบบฝึกหัด UGR-015/}).click();await page.locator('.walkthrough').waitFor();await waitLang();
  assert.ok(await page.locator('.raw-history:not([open])').count());assert.ok(await page.locator('.historical-record details:not([open])').count());
  await page.goBack();await waitLang();await page.goBack();await page.locator('.guide-questions').waitFor();await waitLang();
  await page.getByRole('button',{name:'English'}).click();
  for(const id of ['UGR-36','UGR-27','UGR-20','UGR-22','UGR-60','UGR-62','UGR-64','UGR-26']){
   await opened(page,id);
   assert.ok(await page.locator('.historical-record details:not([open])').count());
   const snapshotRecord=await page.evaluate(id=>SNAPSHOT.requirements.find(r=>r.id===id),id);
   const q=pinnedReview.requirements.find(r=>r.id===id);
   const mapping=pinnedReview.mappings.filter(r=>r.id===id);
   const data=await getExport(page);
   assert.deepEqual(data.requirement,snapshotRecord);
   assert.equal(data.application_build_revision,fullSha);
   assert.equal(data.editorial_review.integrity,'matched_pinned_snapshot_and_review_projection');
   assert.equal(data.editorial_review.publication_authority,'BLOCKED');
   assert.equal(data.editorial_review.requirement_review.reader_guidance_en,q.reader_guidance_en);
   assert.equal(data.editorial_review.requirement_review.reader_guidance_th,q.reader_guidance_th);
   assert.deepEqual(data.editorial_review.requirement_review.scope_risk_flags,q.scope_risk_flags);
   assert.equal(data.editorial_review.requirement_review.may_present_as_verified_legal_duty,false);
   assert.equal(data.editorial_review.historical_citations.length,mapping.length);
   for(const [i,m] of data.editorial_review.historical_citations.entries()){
    const expected=mapping.find(r=>r.pointer===m.pointer);
    for(const k of Object.keys(m))assert.deepEqual(m[k],expected[k],id+':'+i+' '+k);
    assert.equal(m.may_present_as_verified_support,false);
   }
   if(id==='UGR-36')assert.match(await page.locator('.reader-guidance').innerText(),/Five-year minimum.*unsupported/);
   if(id==='UGR-27'){await page.getByRole('button',{name:'View sources'}).click();assert.match(await page.locator('.historical-citation[data-citation-state="mismatch"]').innerText(),/do not rely/)}
  }
  await page.getByRole('button',{name:'Copy link'}).click();
  // Clipboard may be unavailable in file://. A readonly fallback is acceptable.
  const dialog=page.locator('dialog[open]');if(await dialog.count()){assert.ok((await dialog.locator('input').inputValue()).startsWith('file:'));await page.keyboard.press('Escape')}
  assert.deepEqual(errors,[]);
  console.log('Unpacked offline file:// PASS · TH/EN 4 entry routes, Back/Forward preference, synthetic exercise, raw disclosure, 8 exact exports, mismatch/retention warnings, copy');
  await context.close();

  // Negative browser tests use altered bytes from the actual HTTP artifact, never commit or serve them externally.
  const original=fs.readFileSync(path.join(assetDir,'snapshot.js'),'utf8');
  const mutationList=[
   ['snapshot revision',s=>s.revision='0'.repeat(40)],
   ['statement',s=>s.requirements[0].statement='incorrect'],
   ['applicability',s=>s.requirements[0].applicability='incorrect'],
   ['implementation guidance',s=>s.requirements[0].implementation_guidance[0]='incorrect'],
   ['edge locator',s=>s.requirements[0].edges.derives_from[0].locator='Article 123'],
   ['edge edition',s=>s.requirements[0].edges.derives_from[0].version='2024'],
   ['edge REF',s=>s.requirements[0].edges.derives_from[0].ref='REF-EUAIA'],
   ['edge order',s=>s.requirements[0].edges.derives_from.reverse()],
   ['typed absent vs null',s=>s.requirements.flatMap(r=>r.edges.derives_from).find(e=>!Object.hasOwn(e,'locator')).locator=null],
   ['reference edition',s=>s.source_details['REF-EUAIA'].instrument_version='2025']
  ];
  for(const [name,mutate] of mutationList){
   const context=await browser.newContext(),p=await context.newPage();
   const payload=JSON.parse(original.split('const SNAPSHOT = ')[1].trim().replace(/;$/,''));mutate(payload);
   await p.route('**/snapshot.js?*',r=>r.fulfill({contentType:'application/javascript',body:'const SNAPSHOT = '+JSON.stringify(payload)+';'}));
   await p.goto(httpEntry+'#UGR-027');await p.getByRole('heading',{name:/BLOCKED/}).waitFor();
   assert.equal(await p.locator('.guide-routes,.reader-guidance,.historical-citation,.statement,[data-action="export"]').count(),0,name);
   await context.close();
  }
  const ctx=await browser.newContext();const p=await ctx.newPage();
  const app=fs.readFileSync(path.join(assetDir,'app.js'),'utf8');
  await p.route('**/app.js?*',r=>r.fulfill({contentType:'application/javascript',body:app.replace('HISTORICAL_MISMATCH_DO_NOT_RELY','HISTORICAL_PARTIAL_CONTEXT_NOT_EQUIVALENCE')}));
  await p.goto(httpEntry);await p.getByRole('heading',{name:/BLOCKED/}).waitFor();
  assert.equal(await p.locator('.guide-routes,.reader-guidance,.historical-citation,.statement,[data-action="export"]').count(),0);
  await ctx.close();
  console.log('Tampered input browser fail-closed PASS · 10 snapshot mutations, 1 projection mutation, no education/citation/export');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
