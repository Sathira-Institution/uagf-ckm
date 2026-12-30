// Optional browser regression against a local packaged Explorer build.
// No network submission: GitHub links are inspected, not followed.
'use strict';
const assert = require('node:assert/strict');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const {chromium} = require('playwright');

const assets = path.resolve(process.argv[2] || 'explorer');
const expectedBuild = process.argv[3];
if(expectedBuild && !/^[a-f0-9]{40}$/.test(expectedBuild)) throw new Error('Expected full application build SHA');
const server = http.createServer((req, res) => {
  const pathname = new URL(req.url, 'http://localhost').pathname;
  const filename = pathname === '/' ? 'index.html' : pathname.slice(1);
  const contentTypes = {'index.html':'text/html; charset=utf-8','app.js':'application/javascript; charset=utf-8','snapshot.js':'application/javascript; charset=utf-8','style.css':'text/css','build-manifest.json':'application/json'};
  if (!Object.hasOwn(contentTypes, filename)) {res.writeHead(404);res.end();return;}
  res.writeHead(200, {'Content-Type':contentTypes[filename]});
  res.end(fs.readFileSync(path.join(assets, filename)));
});
async function main() {
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const url = 'http://127.0.0.1:'+server.address().port+'/';
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH, args:['--no-sandbox']} : {});
  try {
    for (const [label,width,height] of [['desktop',1440,900],['mobile',390,844]]) {
      const context = await browser.newContext({viewport:{width,height}});
      const page = await context.newPage();
      const errors = [];
      const outbound = [];
      page.on('pageerror', error => errors.push(String(error)));
      await context.route('**/*', route => {
        if (!route.request().url().startsWith(url)) {
          outbound.push(route.request().url());return route.abort();
        }
        return route.continue();
      });
      await page.goto(url+'#UGR-015');
      await page.locator('h1').waitFor();
      if(label==='mobile') await page.getByRole('button',{name:'Browse',exact:true}).click();
      const profile=page.locator('#profile');
      await profile.selectOption('agent');
      assert.equal(await page.locator('#results a').count(),15);
      assert.equal(new URL(page.url()).searchParams.get('profile'),'agent');
      await page.locator('#results a[href="#UGR-017"]').click();
      await page.waitForURL(/#UGR-017$/);
      await page.waitForFunction(()=>document.querySelector('.badges b')?.textContent==='UGR-017');
      assert.match(await page.locator('.profile-context').innerText(),/real-time human intervention/);
      assert.doesNotMatch(await page.locator('.profile-context').innerText(),/Organizations deploying high-risk AI systems/);
      await page.locator('.raw-history summary').click();
      assert.match(await page.locator('.raw-history').innerText(),/Organizations deploying high-risk AI systems/);
      assert.match(await page.locator('.profile-context').innerText(),/all recorded mappings remain pending/);
      if(label==='mobile') await page.getByRole('button',{name:'Browse',exact:true}).click();
      await page.locator('#profile').selectOption('generative');
      assert.equal(await page.locator('#results a').count(),21);
      assert.match(await page.locator('.profile-context').innerText(),/Outside the selected shortlist/);
      await page.locator('#results a[href="#UGR-071"]').click();
      await page.waitForURL(/#UGR-071$/);
      await page.waitForFunction(()=>document.querySelector('.badges b')?.textContent==='UGR-071');
      assert.match(await page.locator('.profile-context').innerText(),/Generative AI/);
      assert.match(await page.locator('.profile-context').innerText(),/AI Agent/);
      await page.reload();
      await page.locator('h1').waitFor();
      assert.equal(await page.locator('#profile').inputValue(),'generative');
      await page.getByRole('button',{name:'Evidence & controls',exact:true}).click();
      for (const id of ['071','015','017']) {
        if(id!=='071') {
          await page.goto(url+'?profile=agent#UGR-'+id);
          await page.waitForFunction(target=>document.querySelector('.badges b')?.textContent===target,'UGR-'+id);
          await page.getByRole('button',{name:'Evidence & controls',exact:true}).click();
        }
        const walkthrough=page.locator('.walkthrough');
        const fixture=JSON.parse(await walkthrough.locator('pre').innerText());
        assert.match(fixture.exercise,/^UGR(71|15|17)-SYN-001$/);
        assert.match(await walkthrough.innerText(),/Expected observations \(not executed results\)/);
        assert.match(await walkthrough.innerText(),/Mapping pending \(not ratified\)/);
        assert.match(await walkthrough.innerText(),/What cannot be concluded/);
      }
      await page.getByRole('button',{name:'Report content or Explorer issue'}).click();
      const form=page.locator('#feedback-form');
      await form.locator('[name="category"]').selectOption('content');
      assert.equal(await form.locator('[name="ugr"]').inputValue(),'UGR-017');
      assert.match(await form.locator('[name="snapshot"]').inputValue(),/^[a-f0-9]{40}$/);
      const build=await form.locator('[name="build"]').inputValue();
      if(expectedBuild) assert.equal(build,expectedBuild);
      assert.match(build,/^(?:[a-f0-9]{40}|UNPACKAGED \/ UNVERIFIED)$/);
      await form.locator('[name="source_edition"]').fill('2024');
      await form.locator('[name="locator"]').fill('Article 14');
      await form.locator('[name="steps"]').fill('Test reproduction only.');
      await form.locator('[name="expected"]').fill('Test observation only.');
      await form.getByRole('button',{name:'Prepare public issue draft'}).click();
      const target=new URL(await page.getByRole('link',{name:'Open draft in GitHub'}).getAttribute('href'));
      assert.equal(target.origin+target.pathname,'https://github.com/Sathira-Institution/uagf-ckm/issues/new');
      const body=target.searchParams.get('body');
      for (const expected of ['UGR-017','Snapshot revision:','Application build revision:','Article 14','Test reproduction only.','Test observation only.','not Canon or Founder ratification']) assert.ok(body.includes(expected),expected);
      assert.equal(await page.getByRole('link',{name:'SECURITY.md'}).count(),1);
      assert.equal(await page.getByRole('link',{name:'security@sathira.institute'}).count(),1);
      await page.keyboard.press('Escape');
      await page.getByRole('button',{name:'ภาษาไทย'}).click();
      assert.match(await page.locator('.profile-context').innerText(),/ร่างตัวอย่าง/);
      await page.getByRole('button',{name:'หลักฐานและมาตรการ',exact:true}).click();
      assert.match(await page.locator('.walkthrough').innerText(),/ข้อมูลสมมติทั้งหมด/);
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);
      assert.deepEqual(errors,[]);
      assert.deepEqual(outbound,[]);
      console.log(label+' '+width+'x'+height+' PASS · '+browser.version()+' · build '+build);
      await context.close();
    }
  } finally {await browser.close();}
}
main().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>server.close());
