// Automated packaged, signed-out desktop/mobile viewport regression, not real user or screen-reader testing.
'use strict';
const assert = require('node:assert/strict');
const {chromium} = require('playwright');
const [entry, expectedBuild] = process.argv.slice(2);
if(!entry||!/^[a-f0-9]{40}$/.test(expectedBuild||'')) throw new Error('Usage: explorer_beginner_smoke.cjs ENTRY_URL FULL_BUILD_SHA');
const origin = new URL(entry).origin;
const snapshot='38c1c20372c020e31137cefdb7e6bdb1d361a7e5';
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,headless:true,args:['--no-sandbox']});
  try{
    for(const [name,width,height] of [['desktop',1440,900],['narrow',340,720],['mobile',390,844]]){
      const ctx=await browser.newContext({viewport:{width,height},hasTouch:name!=='desktop'});
      const page=await ctx.newPage(),errors=[],external=[];
      page.on('pageerror',e=>errors.push(String(e)));
      await ctx.route('**/*',r=>{if(new URL(r.request().url()).origin!==origin){external.push(r.request().url());return r.abort()}return r.continue()});
      const show = text=>page.waitForFunction(t=>document.querySelector('main h1')?.textContent.includes(t),text);
      const openRecord = id=>page.waitForFunction(t=>document.querySelector('.badges b')?.textContent===t,id);
      const landing=page.locator('.guide-page');
      const guide=page.locator('.guide-routes');
      async function checkLayout(){
        const d=await page.evaluate(()=>({viewport:innerWidth,body:document.body.scrollWidth,main:document.querySelector('main').scrollWidth,mainClient:document.querySelector('main').clientWidth,header:document.querySelector('header').scrollWidth,headerClient:document.querySelector('header').clientWidth}));
        assert.equal(d.viewport,width);
        assert.ok(d.body<=width && d.main<=d.mainClient && d.header<=d.headerClient,JSON.stringify(d));
        assert.equal(await page.getByRole('main').count(),1);
        assert.equal(await page.getByRole('heading',{level:1}).count(),1);
      }
      try{
        await page.goto(entry);
        await show('Understand AI governance');
        assert.ok(await landing.isVisible());
        assert.equal(await page.locator('.guide-questions dt').count(),3);
        assert.match(await page.locator('.guide-questions').innerText(),/What is UAGF\?/);
        assert.match(await page.locator('.guide-questions').innerText(),/What problem does it help solve\?/);
        assert.match(await page.locator('.guide-questions').innerText(),/How do I get started\?/);
        assert.equal(await guide.getByRole('link').count(),4);
        assert.ok(!(await page.locator('#library').isVisible()));
        for(const text of ['Draft','Published Historical Snapshot','Pending Verification','Ratified Content','BLOCKED']) assert.ok((await page.locator('.guide-status').innerText()).includes(text),text);
        assert.match(await page.locator('.guide-status a').getAttribute('href'),new RegExp(snapshot+'/docs/authority-contract.md'));
        assert.match(await landing.locator('footer').innerText(),new RegExp(expectedBuild));
        await checkLayout();
        // Keyboard-only route entry; ensure visible focus.
        const learn=guide.getByRole('link',{name:/^Learn/});
        await learn.focus();
        const focus=await page.evaluate(()=>({tag:document.activeElement.tagName,outline:getComputedStyle(document.activeElement).outlineStyle}));
        assert.equal(focus.tag,'A');assert.notEqual(focus.outline,'none');
        await page.keyboard.press('Enter');
        await show('Learn AI governance');
        assert.match(await landing.innerText(),/A familiar example/);
        await page.getByRole('link',{name:'Open UGR-015 · Human oversight'}).click();
        await openRecord('UGR-015');
        assert.match(await page.locator('h1').innerText(),/Human Oversight/);
        const href=await page.getByRole('link',{name:'Original record'}).getAttribute('href');
        assert.ok(href.includes(snapshot+'/ckm-2.0.0-alpha/requirements/UGR-15.yaml'),href);
        // Existing original evidence/authority links remain reachable.
        await page.getByRole('button',{name:'View sources'}).click();
        assert.ok(await page.locator('.source').count()>0);
        assert.match(await page.locator('.source').first().innerText(),/Pending/);
        await page.getByRole('link',{name:'New here? Start here'}).click();
        await show('Understand AI governance');
        await guide.getByRole('link',{name:/^Build/}).click();
        await show('Build with governance in mind');
        await checkLayout();
        await page.getByRole('link',{name:'Explore AI Agent'}).click();
        await openRecord('UGR-015');
        assert.equal(await page.locator('#profile').inputValue(),'agent');
        assert.equal(await page.locator('#results a').count(),15);
        assert.match(await page.locator('.profile-context').innerText(),/Illustrative Draft/);
        await page.getByRole('link',{name:'New here? Start here'}).click();
        await show('Understand AI governance');
        await guide.getByRole('link',{name:/^Practice/}).click();
        await show('Practice evidence review');
        await checkLayout();
        await page.getByRole('link',{name:'Start exercise UGR-015'}).click();
        await openRecord('UGR-015');
        const walk=page.locator('.walkthrough');
        await walk.waitFor();
        assert.match(await walk.innerText(),/Expected observations \(not executed results\)/);
        assert.match(JSON.parse(await walk.locator('pre').innerText()).exercise,/UGR15-SYN-001/);
        assert.match(await page.evaluate(()=>document.activeElement.textContent),/Illustrative/);
        // Optional feedback workflow is reachable, but no outbound action.
        await page.getByRole('button',{name:'Report content or Explorer issue'}).click();
        assert.equal(await page.locator('#feedback-form [name="ugr"]').inputValue(),'UGR-015');
        await page.keyboard.press('Escape');
        await page.getByRole('button',{name:'ภาษาไทย'}).click();
        assert.equal(await page.locator('html').getAttribute('lang'),'th');
        assert.match(await walk.innerText(),/ข้อมูลสมมติทั้งหมด/);
        await page.getByRole('link',{name:'เพิ่งเริ่มใช้? ไปหน้าเริ่มต้น'}).click();
        await show('เข้าใจการกำกับดูแล AI');
        assert.match(await page.locator('.guide-questions').innerText(),/UAGF คืออะไร\?/);
        assert.match(await page.locator('.guide-questions').innerText(),/UAGF ช่วยแก้ปัญหาอะไร\?/);
        assert.match(await page.locator('.guide-questions').innerText(),/ฉันสามารถเริ่มต้นใช้งานอย่างไร\?/);
        assert.equal(await guide.getByRole('link').count(),4);
        await checkLayout();
        await guide.getByRole('link',{name:/^สำรวจ/}).click();
        await openRecord('UGR-015');
        assert.equal(await page.locator('#profile').inputValue(),'');
        assert.equal(await page.locator('#results a').count(),33);
        assert.ok(await page.locator('#network').isVisible());
        // Explore is still the expert-capable search/filter view.
        if(name!=='desktop') await page.getByRole('button',{name:'ค้นหา',exact:true}).click();
        await page.locator('#search').fill('UGR-17');
        assert.equal(await page.locator('#results a').count(),1);
        // Existing explicit deep link stays a record rather than redirecting home.
        await page.goto(entry+'#UGR-017');
        await openRecord('UGR-017');
        assert.equal(await page.locator('.guide-page').count(),0);
        assert.equal(await page.locator('#network a').count(),2);
        assert.deepEqual(errors,[]);
        assert.deepEqual(external,[]);
        console.log(name+' '+width+'×'+height+' PASS · '+browser.version()+' · '+expectedBuild);
      }finally{await ctx.close()}
    }
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
