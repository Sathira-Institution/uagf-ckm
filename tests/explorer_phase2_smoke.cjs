// Phase 2 automated QA: packaged candidate, not a human comprehension or physical-device test.
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const review=JSON.parse(fs.readFileSync(require('node:path').resolve(__dirname,'../docs/reviews/accuracy-gate-2026-12-30.json'),'utf8'));
const {chromium}=require('playwright');
const [entry, expectedBuild]=process.argv.slice(2);
if(!entry||!/^[a-f0-9]{40}$/.test(expectedBuild||''))throw new Error('Usage: explorer_phase2_smoke.cjs ENTRY_URL FULL_BUILD_SHA');
const origin=new URL(entry).origin;
const mismatchKeys=['UGR-20:2','UGR-22:0','UGR-27:1','UGR-60:1','UGR-62:0','UGR-64:0'];
const pad=id=>'UGR-'+id.slice(4).padStart(3,'0');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,headless:true,args:['--no-sandbox']});
 try{
  const ctx=await browser.newContext({viewport:{width:1440,height:900},acceptDownloads:true});
  const page=await ctx.newPage(), errors=[],outbound=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await ctx.route('**/*',r=>{if(new URL(r.request().url()).origin!==origin){outbound.push(r.request().url());return r.abort()}return r.continue()});
  const record=async id=>{await page.goto(entry+'#'+pad(id));await page.waitForFunction(target=>document.querySelector('.badges b')?.textContent===target,pad(id))};
  try{
   await page.goto(entry);
   await page.locator('.guide-questions').waitFor();
   const home=await page.locator('.guide-questions').innerText();
   assert.match(home,/standards, rules and guidance/);
   assert.match(home,/not a competing standard or a compliance certificate/);
   const snapshot=await page.evaluate(()=>SNAPSHOT);
   let count=0,mismatches=[],unavailable=0,edition=0,evidenceUnavailable=0,missing=0;
   for(const r of snapshot.requirements){
    await record(r.id);
    assert.ok(await page.locator('.historical-record').isVisible());
    assert.match(await page.locator('.historical-record').innerText(),/Published Historical Snapshot · not endorsed/);
    assert.match(await page.locator('.historical-record').innerText(),/not a verified legal duty/);
    assert.match(await page.locator('.reader-guidance').innerText(),/Draft source review note/);
    assert.equal(await page.locator('.reader-guidance p').first().textContent(),review.requirements.find(x=>x.id===r.id).reader_guidance_en);
    assert.match(await page.locator('.reader-guidance a').getAttribute('href'),/e29c3d2142e0a951361144b8040ce95164296103/);
    assert.equal(await page.locator('.statement').textContent(),r.statement);
    assert.match(await page.locator('.historical-detail-note').innerText(),/unchanged historical text/);
    assert.match(await page.locator('.connection-note').innerText(),/not confirmed equivalence/);
    if(r.id==='UGR-36')assert.match(await page.locator('.caution').innerText(),/five-year minimum is unsupported/);
    if(['UGR-26','UGR-35','UGR-62','UGR-64'].includes(r.id))assert.ok(await page.locator('.caution').isVisible());
    await page.getByRole('button',{name:'View sources'}).click();
    assert.match(await page.locator('.citations-intro').innerText(),/not offered as supporting evidence/);
    const citations=page.locator('.source .historical-citation');
    assert.equal(await citations.count(),r.edges.derives_from.length);
    for(const [i,e] of r.edges.derives_from.entries()){
     const citation=citations.nth(i), text=await citation.innerText(),kind=await citation.getAttribute('data-citation-state');
     assert.equal(await citation.getAttribute('data-verified-support'),'false');
     const expected=review.mappings.find(m=>m.id===r.id&&m.pointer==='/edges/derives_from/'+i);
     assert.equal(await citation.getAttribute('data-review-pointer'),expected.pointer);
     assert.equal(await citation.getAttribute('data-review-disposition'),expected.display_disposition);
     assert.ok(text.includes(expected.reader_guidance_en));
     assert.match(text,/Historical citation · Pending review/);
     assert.match(text,/Recorded locator \(unverified\)/);
     if(e.locator)assert.ok(text.includes(e.locator),r.id+':'+i);
     else {assert.ok(text.includes('Locator missing'),r.id+':'+i);missing++;}
     if(await citation.getAttribute('data-evidence-unavailable')==='true')evidenceUnavailable++;
     if(kind==='mismatch'){mismatches.push(r.id+':'+i);assert.match(text,/do not rely on it as support/)}
     if(kind==='unavailable')unavailable++;
     if(kind==='edition')edition++;
     count++;
    }
   }
   assert.equal(count,90);assert.deepEqual(mismatches.sort(),mismatchKeys.slice().sort());assert.equal(unavailable,27);
   assert.equal(edition,2);assert.equal(evidenceUnavailable,28);assert.equal(missing,22);
   // Reverse index independently exposes the same historical-only occurrences.
   let reverse=0, reverseMismatch=0;
   await page.getByRole('button',{name:'Browse sources'}).click();
   const names=await page.locator('dialog .source-index-buttons button').allTextContents();
   assert.equal(names.length,7);
   for(const name of names){
    await page.getByRole('button',{name,exact:true}).click();
    const rows=page.locator('dialog .historical-citation');
    reverse+=await rows.count();reverseMismatch+=await page.locator('dialog .historical-citation[data-citation-state="mismatch"]').count();
    assert.equal(await page.locator('dialog .historical-citation:not([data-verified-support="false"])').count(),0);
   }
   assert.equal(reverse,90);assert.equal(reverseMismatch,6);
   await page.keyboard.press('Escape');
   // All synthetic references remain historical too.
   for(const id of ['UGR-15','UGR-17','UGR-71']){
    await record(id);await page.getByRole('button',{name:'Evidence & controls'}).click();
    const rows=page.locator('.walkthrough .historical-citation');
    assert.equal(await rows.count(),snapshot.requirements.find(r=>r.id===id).edges.derives_from.length);
    assert.equal(await page.locator('.walkthrough .historical-citation:not([data-verified-support="false"])').count(),0);
    await page.getByRole('button',{name:'ภาษาไทย'}).click();
    assert.match(await page.locator('.learning-note').innerText(),/ไม่ใช่คำแปลทางการ/);
    assert.equal(await page.locator('.reader-guidance p').first().textContent(),review.requirements.find(x=>x.id===id).reader_guidance_th);
    assert.match(await page.locator('.historical-record').innerText(),/ไม่ใช่การรับรอง/);
    await page.getByRole('button',{name:'English'}).click();
   }
   await record('UGR-27');
   const pending=page.waitForEvent('download');
   await page.getByRole('button',{name:'Export JSON'}).click();
   const file=await pending;const data=JSON.parse(fs.readFileSync(await file.path(),'utf8'));
   assert.match(data.view,/historical selected Alpha fields \(not verified support\)/);
   assert.match(data.disclaimer,/not as verified legal duties, supporting evidence or equivalence/);
   assert.deepEqual(data.requirement,snapshot.requirements.find(r=>r.id==='UGR-27'));
   assert.equal(data.application_build_revision,expectedBuild);
   assert.deepEqual(errors,[]);assert.deepEqual(outbound,[]);
   console.log('Phase2 historical display PASS · 33 statements, 90/90 detail citations, 90/90 reverse citations, 6 mismatches, 28 unavailable exact source texts, 22 missing locators, 3 synthetic source lists; export preserved.');
  }finally{await ctx.close()}
  const mobile=await browser.newContext({viewport:{width:390,height:844},hasTouch:true});
  const p=await mobile.newPage(), mobErrors=[];
  p.on('pageerror',e=>mobErrors.push(String(e)));
  const show=text=>p.waitForFunction(t=>document.querySelector('main h1')?.textContent.includes(t),text);
  const guide=p.locator('.guide-routes');
  try{
   await p.goto(entry);await show('Understand AI governance');
   await p.getByRole('button',{name:'Choose a starting path'}).click();
   assert.equal(await p.evaluate(()=>document.activeElement.id),'start-paths');
   await guide.getByRole('link',{name:/^Learn/}).click();await show('Learn AI governance');
   await p.goBack();await show('Understand AI governance');
   await p.goForward();await show('Learn AI governance');
   await p.getByRole('link',{name:'Open UGR-015 · Human oversight'}).click();await show('Human Oversight');
   await p.goBack();await show('Learn AI governance');
   await p.getByRole('link',{name:'Back to Start here'}).click();await show('Understand AI governance');
   await guide.getByRole('link',{name:/^Build/}).click();await show('Build with governance in mind');
   await p.getByRole('link',{name:'Explore AI Agent'}).click();await show('Human Oversight');
   assert.equal(await p.locator('#profile').inputValue(),'agent');
   await p.getByRole('button',{name:'Browse',exact:true}).click();await p.locator('#profile').selectOption('generative');
   assert.equal(await p.locator('#results a').count(),21);
   await p.keyboard.press('Escape');assert.equal(await p.evaluate(()=>document.activeElement.dataset.action),'browse');
   await p.getByRole('button',{name:'Browse',exact:true}).click();
   await p.locator('#library [data-action="close"]').focus();await p.keyboard.press('Shift+Tab');
   assert.match(await p.evaluate(()=>document.activeElement.closest('#results')?.id||''),/results/);
   await p.keyboard.press('Tab');assert.equal(await p.evaluate(()=>document.activeElement.dataset.action),'close');
   await p.locator('#search').fill('UGR-26');
   assert.equal(await p.locator('#results a').count(),1);
   await p.keyboard.press('Escape');
   await p.getByRole('link',{name:'New here? Start here'}).click();await show('Understand AI governance');
   await guide.getByRole('link',{name:/^Explore/}).click();await show('Human Oversight');
   assert.equal(await p.locator('#profile').inputValue(),'');assert.equal(await p.locator('#search').inputValue(),'');assert.equal(await p.locator('#results a').count(),33);
   await p.getByRole('button',{name:'ภาษาไทย'}).click();
   assert.equal(await p.locator('html').getAttribute('lang'),'th');
   assert.equal(await p.evaluate(()=>document.activeElement.dataset.action),'language');
   await p.getByRole('button',{name:'ค้นหา',exact:true}).click();await p.locator('#search').fill('UGR-17');
   await p.locator('#search').press('Enter');await show('กลไกการแทรกแซง');
   await p.goBack();await show('การกำกับดูแล AI ความเสี่ยงสูง');
   assert.equal(await p.locator('html').getAttribute('lang'),'th');
   await p.getByRole('link',{name:'เพิ่งเริ่มใช้? ไปหน้าเริ่มต้น'}).click();await show('เข้าใจการกำกับดูแล AI');
   assert.match(await p.locator('.guide-questions').innerText(),/มาตรฐาน กฎ และแนวทางที่กระจัดกระจาย/);
   assert.match(await p.locator('.guide-questions').innerText(),/ไม่ได้สร้างมาตรฐานมาแข่งขัน/);
   assert.equal(await guide.getByRole('link').count(),4);
   assert.deepEqual(mobErrors,[]);
   console.log('Phase2 mobile route and keyboard PASS · 390×844 · back/forward, profile/filter reset, lang persistence, jump, trap/escape.');
  }finally{await mobile.close()}
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
