// Optional isolated Chromium regression for the public or packaged Explorer.
// Run with Node and playwright installed. No sign-in or site writes.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');

const [entry, expectedBuild] = process.argv.slice(2);
if (!entry || !/^[0-9a-f]{40}$/.test(expectedBuild || '')) {
  console.error('Usage: node tests/explorer_browser_smoke.cjs ENTRY_URL FULL_BUILD_SHA');
  process.exit(2);
}
function contrast(fg, bg) {
  const luminance = value => {
    const values = value.match(/[\d.]+/g).slice(0, 3).map(v => Number(v) / 255);
    const [r,g,b] = values.map(v => v <= .04045 ? v / 12.92 : ((v+.055)/1.055)**2.4);
    return .2126*r + .7152*g + .0722*b;
  };
  const values = [luminance(fg), luminance(bg)].sort((a,b)=>a-b);
  return (values[1]+.05)/(values[0]+.05);
}
(async()=>{
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || undefined,
    headless:true,
    args:['--no-sandbox']
  });
  console.log('Chromium',browser.version());
  try {
    for (const width of [1363,768,340,390,420]) {
      const mobile = width <= 840;
      const context = await browser.newContext({
        viewport:{width,height:936},hasTouch:mobile,acceptDownloads:true
      });
      // Secure localhost/HTTPS contexts support clipboard permissions.
      const origin = new URL(entry).origin;
      if (origin!=='null') await context.grantPermissions(['clipboard-read','clipboard-write'],{origin});
      try {
        const p = await context.newPage(), errors=[];
        p.on('pageerror',e=>errors.push(e.message));
        const url = new URL(entry); url.hash='UGR-015';
        await p.goto(url.href);
        await p.locator('h1').waitFor();
        assert.match(await p.locator('h1').innerText(),/Human Oversight/);
        assert.equal(await p.getByRole('main').count(),1);
        assert.equal(await p.getByRole('heading',{level:1}).count(),1);
        assert.match(await p.locator('.authority').innerText(),/BLOCKED/);
        assert.equal(await p.locator('#network a').count(),4);
        assert.equal(await p.getByRole('button',{name:'Browse sources'}).count(),1);
        // GitHub link remains accessible at icon-only tablet widths.
        if (width>600) assert.equal(await p.getByRole('link',{name:'GitHub',exact:true}).count(),1);
        const statementColors=await p.locator('.statement').evaluate(el=>[
          getComputedStyle(el).color,getComputedStyle(document.documentElement).backgroundColor
        ]);
        assert.ok(contrast(...statementColors)>=4.5);
        await p.getByRole('button',{name:'Evidence & controls'}).click();
        assert.ok(await p.locator('.walkthrough').isVisible());
        await p.getByRole('button',{name:'List',exact:true}).click();
        assert.equal(await p.locator('.simple .node').count(),4);
        // Tab order + focus ring smoke; no real screen reader in this harness.
        await p.keyboard.press('Tab');
        const focus = await p.evaluate(()=>({
          tag:document.activeElement.tagName,outline:getComputedStyle(document.activeElement).outlineStyle
        }));
        assert.notEqual(focus.tag,'BODY');
        assert.notEqual(focus.outline,'none');
        await p.getByRole('button',{name:'Browse sources'}).click();
        assert.equal(await p.locator('dialog .source-index-buttons button').count(),7);
        await p.getByRole('button',{name:'EU AI Act · 28'}).click();
        assert.equal(await p.locator('dialog a[href="#UGR-027"]').count(),1);
        await p.getByRole('link',{name:'UGR-027 · Deepfake Disclosure'}).click();
        await p.waitForFunction(()=>document.querySelector('h1')?.textContent==='Deepfake Disclosure');
        assert.equal(await p.getByRole('dialog').isVisible(),false);
        await p.getByRole('button',{name:'View sources'}).click();
        assert.equal(await p.locator('.source').count(),2);
        assert.match(await p.locator('.caution').innerText(),/definition/);
        const downloadPromise=p.waitForEvent('download');
        await p.getByRole('button',{name:'Export JSON'}).click();
        const download=await downloadPromise;
        const data=JSON.parse(fs.readFileSync(await download.path(),'utf8'));
        assert.equal(data.application_build_revision,expectedBuild);
        assert.equal(data.requirement.id,'UGR-27');
        assert.equal(data.institutional_release,'BLOCKED');
        assert.equal(data.requirement.edges.derives_from.length,2);
        assert.ok(data.requirement.edges.derives_from.every(e=>e.verification==='pending'));
        assert.equal(data.coverage.gap,12);
        if (origin!=='null') {
          await p.getByRole('button',{name:'Copy link'}).click();
          await p.waitForFunction(()=>document.querySelector('#toast')?.textContent.includes('Link copied'));
          const copied = new URL(await p.evaluate(()=>navigator.clipboard.readText()));
          assert.equal(copied.origin,new URL(entry).origin);
          assert.equal(copied.searchParams.get('v'),expectedBuild);
          assert.equal(copied.hash,'#UGR-027');
        }
        await p.getByRole('button',{name:'ภาษาไทย'}).click();
        assert.equal(await p.locator('html').getAttribute('lang'),'th');
        await p.locator('.historical-record summary').click();
        assert.match(await p.locator('.statement').innerText(),/Deepfake content/);
        if (mobile) await p.getByRole('button',{name:'ค้นหา',exact:true}).click();
        const searchColors=await p.locator('.search').evaluate(el=>[
          getComputedStyle(el).borderTopColor,getComputedStyle(el).backgroundColor
        ]);
        assert.ok(contrast(...searchColors)>=3);
        assert.equal(await p.getByRole('searchbox',{name:'ค้นหาข้อกำหนด'}).count(),1);
        await p.locator('#search').fill('UGR-15');
        assert.equal(await p.locator('#results a').count(),1);
        await p.locator('#results a').click();
        await p.waitForFunction(()=>document.querySelector('h1')?.textContent.includes('การกำกับดูแล'));
        assert.match(await p.locator('h1').innerText(),/การกำกับดูแล/);
        await p.getByRole('button',{name:'เกี่ยวกับ'}).click();
        assert.ok(await p.getByRole('dialog').isVisible());
        await p.keyboard.press('Escape');
        assert.equal(await p.getByRole('dialog').isVisible(),false);
        assert.equal(await p.evaluate(()=>document.activeElement.getAttribute('aria-label')),'เกี่ยวกับ');
        const layout=await p.evaluate(()=>({
          viewport:innerWidth,bodyWidth:document.body.scrollWidth,
          headerWidth:document.querySelector('header').scrollWidth,
          headerClient:document.querySelector('header').clientWidth
        }));
        assert.equal(layout.viewport,width);
        assert.ok(layout.bodyWidth<=width,JSON.stringify(layout));
        assert.ok(layout.headerWidth<=layout.headerClient,JSON.stringify(layout));
        assert.deepEqual(errors,[]);
        console.log(width+' CSS px: PASS',JSON.stringify(layout));
      } finally {await context.close();}
    }
    // Simulated clipboard denial tests the non-destructive copy fallback.
    const fallback = await browser.newContext();
    try {
      await fallback.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{
        configurable:true,value:{writeText:()=>Promise.reject(new Error('synthetic permission denial'))}
      }));
      const page=await fallback.newPage();
      const url=new URL(entry);url.hash='UGR-015';
      await page.goto(url.href);
      await page.getByRole('button',{name:'Copy link'}).click();
      await page.getByRole('dialog').waitFor();
      const manual=new URL(await page.getByRole('textbox',{name:'URL'}).inputValue());
      assert.equal(manual.hash,'#UGR-015');
      assert.equal(manual.searchParams.get('v'),expectedBuild);
      console.log('Clipboard fallback: PASS');
    } finally {await fallback.close();}
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exit(1);});
